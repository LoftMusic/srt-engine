#!/usr/bin/env python3
"""
LLM-Based SRT Corrector — Production Module
============================================
Reads an SRT subtitle file, sends consecutive subtitle blocks to an LLM with
full cross-subtitle context awareness, and writes a corrected SRT file.

Key design decisions:
- **Batch processing:** Groups of ~10–15 subtitles per API call, with a 2-subtitle
  overlap between consecutive batches so the LLM maintains sentence flow.
- **Preservation:** Index numbers and timecodes are never modified.
- **Prompt engineering:** The system prompt explicitly teaches the LLM that
  subtitle N+1 may be a continuation of subtitle N.
- **Resilience:** Exponential back-off retries, streaming support, and
  detailed progress reporting.
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, List, Optional

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("srt_corrector")

# ---------------------------------------------------------------------------
# Configuration helpers
# ---------------------------------------------------------------------------

ENV_PREFIX = "SRT_CORRECTOR_"


def _env(key: str, default: Optional[str] = None) -> Optional[str]:
    return os.getenv(f"{ENV_PREFIX}{key}", default)


def _env_bool(key: str, default: bool = False) -> bool:
    v = _env(key)
    if v is None:
        return default
    return v.lower() in {"1", "true", "yes", "on"}


def _env_int(key: str, default: int) -> int:
    v = _env(key)
    return int(v) if v is not None and v.isdigit() else default


# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------

@dataclass
class Subtitle:
    index: int
    start: str  # raw timecode string, e.g. "00:01:23,456"
    end: str    # raw timecode string
    text: str

    @property
    def srt_block(self) -> str:
        return f"{self.index}\n{self.start} --> {self.end}\n{self.text}\n"


@dataclass
class Batch:
    subtitles: List[Subtitle] = field(default_factory=list)
    start_index: int = 0
    end_index: int = 0


# ---------------------------------------------------------------------------
# SRT parsing
# ---------------------------------------------------------------------------

TIMECODE_RE = re.compile(
    r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})"
)


def parse_srt(path: Path) -> List[Subtitle]:
    """Parse an SRT file into a list of Subtitle objects."""
    raw = path.read_text(encoding="utf-8-sig")
    # Normalise line endings
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")

    subtitles: List[Subtitle] = []
    blocks = re.split(r"\n\n+", raw.strip())

    for block in blocks:
        lines = block.splitlines()
        if not lines:
            continue

        # First line should be the index
        try:
            idx = int(lines[0].strip())
        except ValueError:
            # Some SRTs have blank lines before the index; try second line
            if len(lines) > 1:
                try:
                    idx = int(lines[1].strip())
                    lines = lines[1:]
                except ValueError:
                    logger.debug("Skipping malformed block:\n%s", block)
                    continue
            else:
                continue

        # Find timecode line
        tc_match = None
        tc_line_idx = -1
        for i, line in enumerate(lines[1:], start=1):
            tc_match = TIMECODE_RE.search(line)
            if tc_match:
                tc_line_idx = i
                break

        if tc_match is None or tc_line_idx == -1:
            logger.debug("No timecode found in block %d", idx)
            continue

        start_tc, end_tc = tc_match.group(1), tc_match.group(2)
        text = "\n".join(lines[tc_line_idx + 1 :]).strip()

        subtitles.append(Subtitle(index=idx, start=start_tc, end=end_tc, text=text))

    logger.info("Parsed %d subtitles from %s", len(subtitles), path)
    return subtitles


# ---------------------------------------------------------------------------
# Batching with overlap
# ---------------------------------------------------------------------------


def create_batches(
    subtitles: List[Subtitle],
    batch_size: int = 12,
    overlap: int = 2,
) -> List[Batch]:
    """Split subtitles into overlapping batches."""
    batches: List[Batch] = []
    i = 0
    n = len(subtitles)
    while i < n:
        j = min(i + batch_size, n)
        batch_subs = subtitles[i:j]
        batches.append(
            Batch(
                subtitles=batch_subs,
                start_index=batch_subs[0].index,
                end_index=batch_subs[-1].index,
            )
        )
        if j == n:
            break
        i = max(0, j - overlap)
    logger.info(
        "Created %d batches (size≈%d, overlap=%d) from %d subtitles",
        len(batches),
        batch_size,
        overlap,
        n,
    )
    return batches


# ---------------------------------------------------------------------------
# Prompt engineering
# ---------------------------------------------------------------------------

_SYSTEM_PROMPT = (
    "You are an expert subtitle corrector. Your task is to fix spelling, grammar, "
    "punctuation, and diacritics in subtitle text while PRESERVING every speaker's "
    "original words.\n\n"
    "CRITICAL CONTEXT RULES:\n"
    "1. Subtitles are consecutive speech chunks. Subtitle N+1 may be the CONTINUATION "
    "   of the sentence that started in subtitle N.\n"
    "2. Use commas when speech clearly continues across subtitle boundaries.\n"
    "3. Use periods and capitalise the next subtitle ONLY when a sentence truly ends.\n"
    "4. NEVER capitalise mid-sentence words that happen to start a new subtitle line.\n"
    "5. Remove filler sounds (um, ah, hm, ă, âh, etc.) ONLY when they stand alone; "
    "   keep them when they're part of a real word.\n"
    "6. Add missing diacritics (e.g. Romanian: ș ț ă â î) without changing words.\n"
    "7. Fix obvious typos and grammar, but NEVER alter the speaker's meaning.\n\n"
    "OUTPUT FORMAT:\n"
    "Return ONLY a JSON object with this exact shape:\n"
    '{"corrections": [{"index": 1, "text": "corrected text"}, ...]}\n'
    "The 'index' must match the original subtitle index exactly.\n"
    "Do NOT include markdown code blocks, explanations, or any extra text.\n"
)


def _batch_to_user_prompt(batch: Batch) -> str:
    lines: List[str] = [
        "Correct the following consecutive subtitles. Remember: a subtitle may continue "
        "the sentence from the previous one.",
        "",
    ]
    for sub in batch.subtitles:
        lines.append(f"[{sub.index}] {sub.start} --> {sub.end}")
        lines.append(sub.text)
        lines.append("")
    lines.append("Return ONLY the JSON object.")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# LLM client
# ---------------------------------------------------------------------------

class LLMClient:
    def __init__(
        self,
        base_url: str = "http://127.0.0.1:18788/v1",
        api_key: Optional[str] = None,
        model: str = "default",
        timeout: float = 120.0,
        max_retries: int = 5,
        stream: bool = False,
    ):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key or "not-needed"
        self.model = model
        self.timeout = timeout
        self.max_retries = max_retries
        self.stream = stream
        self._session = None

    # ------------------------------------------------------------------
    # HTTP helpers
    # ------------------------------------------------------------------

    def _ensure_session(self):
        if self._session is None:
            try:
                import requests
            except ImportError as exc:
                raise RuntimeError(
                    "The 'requests' library is required. Install it with: pip install requests"
                ) from exc
            self._session = requests.Session()
            self._session.headers.update(
                {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                }
            )
        return self._session

    def _chat_endpoint(self) -> str:
        return f"{self.base_url}/chat/completions"

    # ------------------------------------------------------------------
    # Retry wrapper with exponential back-off
    # ------------------------------------------------------------------

    def _post_with_retry(self, payload: dict) -> dict:
        session = self._ensure_session()
        endpoint = self._chat_endpoint()
        for attempt in range(1, self.max_retries + 1):
            try:
                resp = session.post(
                    endpoint,
                    json=payload,
                    timeout=self.timeout,
                    stream=self.stream,
                )
                # Handle rate-limit / transient HTTP errors
                if resp.status_code == 429 or 500 <= resp.status_code < 600:
                    wait = min(2 ** (attempt - 1), 60)
                    logger.warning(
                        "HTTP %d on attempt %d/%d — retrying in %.1fs",
                        resp.status_code,
                        attempt,
                        self.max_retries,
                        wait,
                    )
                    time.sleep(wait)
                    continue
                resp.raise_for_status()

                if self.stream:
                    return self._parse_stream(resp)
                return resp.json()
            except Exception as exc:  # noqa: BLE001
                wait = min(2 ** (attempt - 1), 60)
                logger.warning(
                    "Error on attempt %d/%d (%s) — retrying in %.1fs",
                    attempt,
                    self.max_retries,
                    type(exc).__name__,
                    wait,
                )
                if attempt == self.max_retries:
                    raise RuntimeError(
                        f"Failed after {self.max_retries} attempts: {exc}"
                    ) from exc
                time.sleep(wait)
        # Should never reach here
        raise RuntimeError("Unexpected exit from retry loop")

    # ------------------------------------------------------------------
    # Stream parsing
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_stream(response) -> dict:
        content_parts: List[str] = []
        for line in response.iter_lines(decode_unicode=True):
            if not line or not line.strip():
                continue
            if line.startswith("data: "):
                data = line[6:]
                if data.strip() == "[DONE]":
                    break
                try:
                    chunk = json.loads(data)
                    delta = chunk.get("choices", [{}])[0].get("delta", {})
                    if "content" in delta:
                        content_parts.append(delta["content"])
                except json.JSONDecodeError:
                    continue
        full_content = "".join(content_parts).strip()
        # Wrap in the standard completions envelope
        return {
            "choices": [
                {
                    "message": {
                        "role": "assistant",
                        "content": full_content,
                    }
                }
            ]
        }

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def correct_batch(self, batch: Batch) -> List[Subtitle]:
        """Send a batch to the LLM and return corrected Subtitle objects."""
        user_prompt = _batch_to_user_prompt(batch)
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": _SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.2,
            "max_tokens": 4096,
            "stream": self.stream,
        }

        logger.debug(
            "Sending batch %d-%d to LLM (%d subtitles)",
            batch.start_index,
            batch.end_index,
            len(batch.subtitles),
        )
        t0 = time.perf_counter()
        response = self._post_with_retry(payload)
        latency = time.perf_counter() - t0
        logger.debug("LLM response received in %.2fs", latency)

        raw_content = (
            response.get("choices", [{}])[0]
            .get("message", {})
            .get("content", "")
            .strip()
        )

        # Try to extract JSON from possible markdown fences
        json_text = _extract_json(raw_content)
        corrections = _parse_corrections(json_text, batch)
        return corrections


# ---------------------------------------------------------------------------
# JSON extraction / parsing helpers
# ---------------------------------------------------------------------------


def _extract_json(text: str) -> str:
    """Strip markdown fences and isolate the JSON object."""
    # Remove markdown code fences if present
    fence_pattern = re.compile(r"```(?:json)?\s*(.*?)```", re.DOTALL | re.IGNORECASE)
    m = fence_pattern.search(text)
    if m:
        return m.group(1).strip()
    # If the text starts/ends with braces, assume it's already JSON
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        return text[start : end + 1]
    return text


def _parse_corrections(json_text: str, batch: Batch) -> List[Subtitle]:
    """Parse LLM response into corrected Subtitle objects."""
    try:
        data = json.loads(json_text)
    except json.JSONDecodeError as exc:
        logger.error("Invalid JSON from LLM: %s", exc)
        logger.debug("Raw content:\n%s", json_text)
        # Fallback: return originals unmodified so we don't lose data
        return list(batch.subtitles)

    corrections = data.get("corrections", [])
    if not isinstance(corrections, list):
        logger.error("'corrections' is not a list — returning originals")
        return list(batch.subtitles)

    # Build a lookup from original subtitles by index
    orig_by_index = {sub.index: sub for sub in batch.subtitles}
    corrected: List[Subtitle] = []

    for entry in corrections:
        idx = entry.get("index")
        new_text = entry.get("text", "").strip()
        orig = orig_by_index.get(idx)
        if orig is None:
            logger.warning("LLM returned unknown index %d — skipping", idx)
            continue
        corrected.append(
            Subtitle(
                index=orig.index,
                start=orig.start,
                end=orig.end,
                text=new_text if new_text else orig.text,
            )
        )

    # Ensure we haven't dropped any subtitles
    corrected_indices = {sub.index for sub in corrected}
    for sub in batch.subtitles:
        if sub.index not in corrected_indices:
            logger.warning("LLM omitted index %d — keeping original", sub.index)
            corrected.append(sub)

    corrected.sort(key=lambda s: s.index)
    return corrected


# ---------------------------------------------------------------------------
# Stitching batches back together (overlap deduplication)
# ---------------------------------------------------------------------------


def stitch_batches(batches: List[List[Subtitle]], overlap: int) -> List[Subtitle]:
    """Merge corrected batches, keeping the *last* occurrence of overlapped subtitles."""
    if not batches:
        return []

    final: List[Subtitle] = list(batches[0])
    for next_batch in batches[1:]:
        if overlap <= 0:
            final.extend(next_batch)
            continue
        # Overlap: drop the last `overlap` items from `final` and replace with next_batch
        final = final[:-overlap] + list(next_batch)
    return final


# ---------------------------------------------------------------------------
# Main correction pipeline
# ---------------------------------------------------------------------------


def correct_srt(
    input_path: Path,
    output_path: Path,
    client: LLMClient,
    batch_size: int = 12,
    overlap: int = 2,
) -> None:
    """End-to-end correction pipeline."""
    subtitles = parse_srt(input_path)
    if not subtitles:
        logger.error("No subtitles found in %s", input_path)
        sys.exit(1)

    batches = create_batches(subtitles, batch_size=batch_size, overlap=overlap)
    corrected_batches: List[List[Subtitle]] = []

    total = len(batches)
    for i, batch in enumerate(batches, start=1):
        logger.info(
            "[%d/%d] Correcting subtitles %d → %d …",
            i,
            total,
            batch.start_index,
            batch.end_index,
        )
        corrected = client.correct_batch(batch)
        corrected_batches.append(corrected)

    final_subtitles = stitch_batches(corrected_batches, overlap=overlap)

    # Sanity check: indices must be monotonically increasing and match original count
    if len(final_subtitles) != len(subtitles):
        logger.warning(
            "Subtitle count mismatch: original=%d, corrected=%d",
            len(subtitles),
            len(final_subtitles),
        )

    _write_srt(output_path, final_subtitles)
    logger.info("Wrote corrected SRT to %s", output_path)


def _write_srt(path: Path, subtitles: Iterable[Subtitle]) -> None:
    """Write a list of Subtitle objects to an SRT file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for sub in subtitles:
            fh.write(sub.srt_block)
            fh.write("\n")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="LLM-based SRT subtitle corrector with cross-subtitle context awareness."
    )
    p.add_argument("input", type=Path, help="Path to input SRT file")
    p.add_argument("output", type=Path, help="Path to output SRT file")
    p.add_argument(
        "--url",
        default=_env("API_URL", "http://127.0.0.1:18788/v1"),
        help="OpenAI-compatible base URL (env: SRT_CORRECTOR_API_URL)",
    )
    p.add_argument(
        "--api-key",
        default=_env("API_KEY", "not-needed"),
        help="API key (env: SRT_CORRECTOR_API_KEY)",
    )
    p.add_argument(
        "--model",
        default=_env("MODEL", "default"),
        help="Model name (env: SRT_CORRECTOR_MODEL)",
    )
    p.add_argument(
        "--batch-size",
        type=int,
        default=_env_int("BATCH_SIZE", 12),
        help="Subtitles per API call (env: SRT_CORRECTOR_BATCH_SIZE)",
    )
    p.add_argument(
        "--overlap",
        type=int,
        default=_env_int("OVERLAP", 2),
        help="Overlapping subtitles between batches (env: SRT_CORRECTOR_OVERLAP)",
    )
    p.add_argument(
        "--stream",
        action="store_true",
        default=_env_bool("STREAM", False),
        help="Enable streaming responses (env: SRT_CORRECTOR_STREAM)",
    )
    p.add_argument(
        "--retries",
        type=int,
        default=_env_int("RETRIES", 5),
        help="Max retry attempts (env: SRT_CORRECTOR_RETRIES)",
    )
    p.add_argument(
        "--timeout",
        type=float,
        default=float(_env("TIMEOUT", "120")),
        help="HTTP timeout seconds (env: SRT_CORRECTOR_TIMEOUT)",
    )
    p.add_argument(
        "--verbose", "-v", action="store_true", help="Enable debug logging"
    )
    return p


def main(argv: Optional[List[str]] = None) -> int:
    args = _build_parser().parse_args(argv)
    if args.verbose:
        logger.setLevel(logging.DEBUG)

    client = LLMClient(
        base_url=args.url,
        api_key=args.api_key,
        model=args.model,
        timeout=args.timeout,
        max_retries=args.retries,
        stream=args.stream,
    )

    correct_srt(
        input_path=args.input,
        output_path=args.output,
        client=client,
        batch_size=args.batch_size,
        overlap=args.overlap,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
