#!/usr/bin/env python3
"""
SRT Engine - Production subtitle generation pipeline.
Supports: video -> audio extraction -> transcription -> LLM correction -> SRT/VTT/TXT output.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Optional

from faster_whisper import WhisperModel
from openai import OpenAI

# --------------------------------------------------
# Helpers
# --------------------------------------------------

AUDIO_EXTENSIONS = {".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg", ".opus", ".wma"}
VIDEO_EXTENSIONS = {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".m4v"}
SRT_EXTENSIONS = {".srt", ".vtt", ".ass", ".ssa"}


def _log(stage: str, message: str):
    timestamp = time.strftime("%H:%M:%S")
    print(f"[{timestamp}] [{stage}] {message}", flush=True)


def _guess_type(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in VIDEO_EXTENSIONS:
        return "video"
    if ext in AUDIO_EXTENSIONS:
        return "audio"
    if ext in SRT_EXTENSIONS:
        return "subtitle"
    return "unknown"


def _progress_bar(stage: str, current: int, total: int, width: int = 40):
    pct = current / total if total else 0
    filled = int(width * pct)
    bar = "#" * filled + "-" * (width - filled)
    print(f"\r  [{stage}] {bar} {current}/{total} ({pct:.0%})", end="", flush=True)


def _finish_progress():
    print()


# --------------------------------------------------
# Audio extraction
# --------------------------------------------------

AUDIO_CACHE = {}


def extract_audio(video_path: Path, output_dir: Optional[Path] = None) -> Path:
    """Extract 16kHz mono WAV from video; cache by input path."""
    if str(video_path) in AUDIO_CACHE:
        _log("AUDIO", f"Using cached audio: {AUDIO_CACHE[str(video_path)]}")
        return AUDIO_CACHE[str(video_path)]

    _log("AUDIO", f"Extracting audio from {video_path.name} ...")
    out_dir = output_dir or Path(tempfile.gettempdir())
    audio_path = out_dir / f"{video_path.stem}_16k.wav"

    cmd = [
        "ffmpeg", "-y", "-i", str(video_path),
        "-vn", "-acodec", "pcm_s16le",
        "-ar", "16000", "-ac", "1",
        str(audio_path)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {result.stderr}")

    AUDIO_CACHE[str(video_path)] = audio_path
    _log("AUDIO", f"Saved to {audio_path}")
    return audio_path


# --------------------------------------------------
# Transcription (faster-whisper)
# --------------------------------------------------

MODEL: Optional[WhisperModel] = None


def get_whisper_model(model_path: str, device: str):
    global MODEL
    if MODEL is None:
        _log("WHISPER", f"Loading model from {model_path} on {device} ...")
        MODEL = WhisperModel(model_path, device=device, compute_type="int8")
        _log("WHISPER", "Model loaded.")
    return MODEL


def transcribe(
    audio_path: Path,
    model_path: str = r"C:\Users\Edy\.openclaw\models\whisper\faster-whisper-large-v3",
    device: str = "cpu",
    language: Optional[str] = None,
) -> list[dict]:
    """Return list of segments: [{start, end, text}, ...]"""
    model = get_whisper_model(model_path, device)
    _log("WHISPER", f"Transcribing {audio_path.name} ...")

    segments_gen, info = model.transcribe(
        str(audio_path),
        language=language,
        beam_size=5,
        vad_filter=True,
        vad_parameters=dict(min_silence_duration_ms=500),
    )

    detected = info.language if info.language_probability > 0.5 else "unk"
    _log("WHISPER", f"Detected language: {detected} (prob {info.language_probability:.2f})")

    segments = []
    for seg in segments_gen:
        segments.append(
            {
                "start": round(seg.start, 3),
                "end": round(seg.end, 3),
                "text": seg.text.strip(),
            }
        )
        if len(segments) % 10 == 0:
            _log("WHISPER", f"  ... processed {len(segments)} segments")

    _log("WHISPER", f"Done - {len(segments)} segments.")
    return segments, detected


# --------------------------------------------------
# SRT formatting
# --------------------------------------------------


def _to_timestamp(seconds: float, fmt: str = "srt") -> str:
    """Convert seconds to SRT or VTT timestamp."""
    hrs = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = seconds % 60
    if fmt == "vtt":
        return f"{hrs:02d}:{mins:02d}:{secs:06.3f}"
    return f"{hrs:02d}:{mins:02d}:{secs:06.3f}".replace(".", ",")


def write_srt(segments: list[dict], path: Path, fmt: str = "srt"):
    """Write segments to SRT/VTT/TXT."""
    _log("WRITE", f"Writing {fmt.upper()} to {path}")
    path.parent.mkdir(parents=True, exist_ok=True)

    if fmt == "txt":
        full_text = " ".join(s["text"] for s in segments)
        path.write_text(full_text, encoding="utf-8")
        return

    lines = []
    if fmt == "vtt":
        lines.append("WEBVTT\n")

    for i, seg in enumerate(segments, start=1):
        start_ts = _to_timestamp(seg["start"], fmt)
        end_ts = _to_timestamp(seg["end"], fmt)
        if fmt == "vtt":
            lines.append(f"{start_ts} --> {end_ts}\n{seg['text']}\n")
        else:
            lines.append(f"{i}\n{start_ts} --> {end_ts}\n{seg['text']}\n")

    path.write_text("\n".join(lines), encoding="utf-8")
    _log("WRITE", f"Wrote {len(segments)} cues.")


# --------------------------------------------------
# LLM correction
# --------------------------------------------------


def _build_correction_prompt(segments_text: str, language: str) -> str:
    return (
        f"You are a professional subtitle proofreader. "
        f"The following subtitle segments are in language '{language}'.\n"
        f"Fix ONLY spelling, grammar, and punctuation errors. "
        f"Do NOT change meaning, add commentary, or alter timing.\n"
        f"Return a JSON array with the corrected segments only. "
        f"Each item: {{'text': 'corrected text'}}. "
        f"Preserve the original order and count.\n\n"
        f"---SEGMENTS---\n{segments_text}\n---END---"
    )


def correct_segments(
    segments: list[dict],
    language: str,
    api_url: str,
    api_key: str,
    batch_size: int = 12,
    model: str = "qwen3.5:cloud",
) -> list[dict]:
    """Correct subtitle segments via LLM in overlapping batches."""
    client = OpenAI(base_url=api_url, api_key=api_key)
    total = len(segments)
    corrected = segments.copy()

    _log("CORRECT", f"Sending {total} segments in batches of {batch_size} ...")
    _progress_bar("CORRECT", 0, total)

    overlap = 2
    i = 0
    while i < total:
        batch_end = min(i + batch_size, total)
        batch = segments[i:batch_end]

        # Build text representation
        batch_text = "\n".join(
            f"[{idx}] {seg['text']}" for idx, seg in enumerate(batch, start=i)
        )
        prompt = _build_correction_prompt(batch_text, language)

        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are a subtitle proofreader. Return valid JSON arrays only."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.1,
                max_tokens=4096,
            )
            raw = response.choices[0].message.content.strip()

            # Extract JSON array
            json_match = re.search(r'\[.*?\]', raw, re.DOTALL)
            if json_match:
                results = json.loads(json_match.group())
                for j, item in enumerate(results):
                    idx = i + j
                    if idx < total and isinstance(item, dict) and "text" in item:
                        corrected[idx]["text"] = item["text"]
            else:
                _log("CORRECT", f"  Batch {i}-{batch_end}: no JSON, skipping correction")

        except Exception as exc:
            _log("CORRECT", f"  Batch {i}: parse error ({exc}), keeping original")

        _progress_bar("CORRECT", batch_end, total)
        i += batch_size - overlap

    _finish_progress()
    _log("CORRECT", f"Done - {len(corrected)} segments.")
    return corrected


# --------------------------------------------------
# Pipeline orchestration
# --------------------------------------------------

TEMP_FILES = []


def cleanup():
    for p in TEMP_FILES:
        try:
            if p.exists():
                p.unlink()
        except Exception:
            pass
    TEMP_FILES.clear()


def run_pipeline(args) -> Path:
    input_path = Path(args.input_file).resolve()
    if not input_path.exists():
        raise FileNotFoundError(f"Input not found: {input_path}")

    input_type = _guess_type(input_path)
    _log("START", f"Input: {input_path.name} (type={input_type})")

    # Determine output path
    if args.output:
        output_path = Path(args.output).resolve()
    else:
        output_path = input_path.with_suffix(f".{args.format}")

    # Case 1: correct-only on existing subtitle
    if args.correct_only:
        if input_type != "subtitle":
            raise ValueError("--correct-only requires an SRT/VTT/ASS input file")

        _log("PIPELINE", "Mode: correct-only")
        # Read raw SRT
        raw = input_path.read_text(encoding="utf-8")
        # Simple parse to segments
        segments = []
        blocks = re.split(r"\n\s*\n", raw.strip())
        for block in blocks:
            lines = block.strip().splitlines()
            if len(lines) < 3:
                continue
            tc_match = re.search(r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})", lines[1])
            if not tc_match:
                continue
            start = _parse_timecode(tc_match.group(1))
            end = _parse_timecode(tc_match.group(2))
            text = "\n".join(lines[2:]).strip()
            segments.append({"start": start, "end": end, "text": text})

        segments = correct_segments(
            segments,
            args.lang if args.lang != "auto" else "en",
            args.api_url,
            args.api_key,
            args.batch_size,
        )
        write_srt(segments, output_path, args.format)
        return output_path

    # Case 2: video -> audio -> transcribe -> correct -> output
    if input_type == "video":
        audio_path = extract_audio(input_path)
        TEMP_FILES.append(audio_path)
    elif input_type == "audio":
        audio_path = input_path
    else:
        raise ValueError(f"Unsupported input type: {input_type}. Provide video, audio, or use --correct-only with SRT.")

    # Transcribe
    segments, detected_lang = transcribe(
        audio_path,
        model_path=r"C:\Users\Edy\.openclaw\models\whisper\faster-whisper-large-v3",
        device=args.device,
        language=args.lang if args.lang != "auto" else None,
    )

    # Correct
    if not args.no_correct:
        lang = args.lang if args.lang != "auto" else detected_lang
        segments = correct_segments(
            segments,
            lang,
            args.api_url,
            args.api_key,
            args.batch_size,
        )

    write_srt(segments, output_path, args.format)
    _log("DONE", f"Saved to {output_path}")

    if not args.keep_temp:
        cleanup()

    return output_path


def _parse_timecode(tc: str) -> float:
    """Parse SRT timecode to seconds."""
    tc = tc.replace(",", ".")
    parts = tc.split(":")
    if len(parts) == 3:
        return float(parts[0]) * 3600 + float(parts[1]) * 60 + float(parts[2])
    return 0.0


# --------------------------------------------------
# CLI
# --------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="srt-engine",
        description="Production SRT generation engine. Video/audio -> transcription -> LLM correction -> subtitle file.",
    )
    p.add_argument("input_file", help="Input video, audio, or subtitle file")
    p.add_argument("-o", "--output", help="Output subtitle path (default: input stem + .srt)")
    p.add_argument("--lang", default="auto", help="Language code or 'auto' (default: auto)")
    p.add_argument("--no-correct", action="store_true", help="Skip LLM correction")
    p.add_argument("--correct-only", action="store_true", help="Run correction on existing SRT; skip transcription")
    p.add_argument("--model", default=r"C:\Users\Edy\.openclaw\models\whisper\faster-whisper-large-v3", help="Path to Whisper model directory (default: local large-v3)")
    p.add_argument("--batch-size", type=int, default=12, help="LLM correction batch size (default: 12)")
    p.add_argument("--api-url", default=os.getenv("SRT_API_URL", "http://127.0.0.1:1234/v1"), help="LLM API endpoint")
    p.add_argument("--api-key", default=os.getenv("SRT_API_KEY", "lm-studio"), help="LLM API key")
    p.add_argument("--device", default="cpu", choices=["cpu", "cuda"], help="Whisper device (default: cpu)")
    p.add_argument("--format", default="srt", choices=["srt", "vtt", "txt"], help="Output format (default: srt)")
    p.add_argument("--keep-temp", action="store_true", help="Keep temporary extracted audio")
    return p


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        output = run_pipeline(args)
        print(f"\n[OK] Success: {output}")
        sys.exit(0)
    except Exception as exc:
        _log("ERROR", str(exc))
        cleanup()
        print(f"\n[FAIL] Failed: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
