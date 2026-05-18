#!/usr/bin/env python3
"""
SRT Generation Engine — Core Transcription Module
=================================================
Production-ready transcription with:
  • Audio/video input (auto audio extraction via ffmpeg)
  • faster-whisper-large-v3 (CPU, int8)
  • Language auto-detect with --lang override
  • VAD + word-level timestamp alignment
  • Sentence-aware segmentation (merges short segments into proper sentences)
  • Proper SRT output with progress reporting
"""

import argparse
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Iterator, List, Tuple

try:
    from faster_whisper import WhisperModel
except ImportError as exc:
    sys.exit("ERROR: faster-whisper is not installed. Run: pip install faster-whisper")

# ── Configuration ──────────────────────────────────────────────────────────
MODEL_PATH = os.environ.get(
    "WHISPER_MODEL_PATH",
    r"C:\Users\Edy\.openclaw\models\whisper\faster-whisper-large-v3",
)
DEVICE = "cpu"
COMPUTE_TYPE = "int8"

# Sentence segmentation thresholds
MAX_SEGMENT_DURATION = 8.0      # seconds
MAX_SEGMENT_CHARS = 80          # characters
MIN_SEGMENT_DURATION = 0.5      # seconds (avoid sub-second flashes)
SENTENCE_END_PUNCT = {'.', '!', '?', '。', '！', '？'}

# ── FFmpeg helpers ───────────────────────────────────────────────────────────

FFMPEG_CMD = "ffmpeg"


def _has_ffmpeg() -> bool:
    try:
        subprocess.run([FFMPEG_CMD, "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return True
    except Exception:
        return False


def _is_video_file(path: Path) -> bool:
    """Quick heuristic: probe with ffprobe or fall back to extension."""
    ext = path.suffix.lower()
    video_exts = {'.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm', '.m4v', '.mpeg', '.mpg'}
    if ext in video_exts:
        return True
    # If ffprobe is available, do a real probe
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(path)],
            capture_output=True, text=True, timeout=10,
        )
        return "video" in result.stdout.lower()
    except Exception:
        return False


def extract_audio(video_path: Path, output_wav: Path) -> Path:
    """Extract 16 kHz mono WAV from any ffmpeg-readable source."""
    cmd = [
        FFMPEG_CMD,
        "-y", "-i", str(video_path),
        "-vn",               # no video
        "-acodec", "pcm_s16le",
        "-ac", "1",          # mono
        "-ar", "16000",      # 16 kHz (Whisper native)
        "-f", "wav",
        str(output_wav),
    ]
    print(f"[INFO] Extracting audio → {output_wav}")
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed to extract audio:\n{result.stderr}")
    return output_wav


# ── Transcription ────────────────────────────────────────────────────────────

class ProgressReporter:
    """Simple % reporter based on wall-clock progress callback."""
    def __init__(self, total_duration: float):
        self.total = total(duration, 0.0)
        self.last_pct = -1
        self.t0 = time.time()

    def update(self, current_time: float):
        if self.total <= 0:
            return
        pct = min(100.0, int(current_time / self.total * 100))
        if pct != self.last_pct:
            elapsed = time.time() - self.t0
            eta = (elapsed / (pct or 1)) * (100 - pct) if pct > 0 else 0
            print(f"[PROGRESS] {pct:3d}%  ({current_time:.1f}s / {self.total:.1f}s)  ETA: {eta:.0f}s")
            self.last_pct = pct


def _format_time(seconds: float) -> str:
    """SRT time format: HH:MM:SS,mmm"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def _ends_sentence(text: str) -> bool:
    """Check if text ends with a sentence terminator."""
    stripped = text.rstrip()
    if not stripped:
        return False
    return stripped[-1] in SENTENCE_END_PUNCT


def _merge_word_segments(segments: Iterator) -> List[Tuple[float, float, str]]:
    """
    Merge Whisper's word-level segments into sentence-level chunks.
    Rules:
      1. Combine adjacent words until hitting sentence-ending punctuation.
      2. If no punctuation before MAX_SEGMENT_DURATION / MAX_SEGMENT_CHARS,
         force-split at the nearest word boundary.
      3. Never go below MIN_SEGMENT_DURATION (unless it's the last word).
    Returns list of (start, end, text).
    """
    words = []
    for segment in segments:
        for word in getattr(segment, "words", []) or []:
            # word is a dict or SimpleNamespace with start/end/word keys
            w = word if isinstance(word, dict) else word.__dict__
            words.append((float(w["start"]), float(w["end"]), str(w["word"]).strip()))

    if not words:
        return []

    merged: List[Tuple[float, float, str]] = []
    cur_start = words[0][0]
    cur_end = words[0][1]
    buf_text = words[0][2]

    def _flush():
        nonlocal cur_start, cur_end, buf_text
        text = buf_text.strip()
        if text:
            merged.append((cur_start, cur_end, text))
        if i + 1 < len(words):
            cur_start, cur_end, buf_text = words[i + 1]

    i = 1
    while i < len(words):
        w_start, w_end, w_text = words[i]
        dur = w_end - cur_start
        chars = len(buf_text) + 1 + len(w_text)

        # Rule A: would exceed hard limits?
        exceed_hard = dur > MAX_SEGMENT_DURATION or chars > MAX_SEGMENT_CHARS
        # Rule B: current buffer already has sentence end?
        already_sentence = _ends_sentence(buf_text)

        if already_sentence and dur >= MIN_SEGMENT_DURATION:
            # flush existing buffer, start new
            merged.append((cur_start, cur_end, buf_text.strip()))
            cur_start, cur_end, buf_text = w_start, w_end, w_text
        elif exceed_hard:
            # force flush before this word
            merged.append((cur_start, cur_end, buf_text.strip()))
            cur_start, cur_end, buf_text = w_start, w_end, w_text
        else:
            # append word
            buf_text += " " + w_text
            cur_end = w_end

        i += 1

    # flush remaining
    if buf_text.strip():
        merged.append((cur_start, cur_end, buf_text.strip()))

    # post-merge: ensure final segment isn't tiny
    if len(merged) >= 2:
        if (merged[-1][1] - merged[-1][0]) < MIN_SEGMENT_DURATION:
            a_start, a_end, a_text = merged[-2]
            b_start, b_end, b_text = merged[-1]
            merged[-2] = (a_start, b_end, (a_text + " " + b_text).strip())
            merged.pop()

    return merged


def _get_media_duration(path: Path) -> float:
    """Use ffprobe to get duration in seconds."""
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
            capture_output=True, text=True, timeout=10,
        )
        return float(result.stdout.strip())
    except Exception:
        return 0.0


def transcribe(
    media_path: Path,
    output_srt: Path,
    model_path: str = MODEL_PATH,
    language: str = None,
    device: str = DEVICE,
    compute_type: str = COMPUTE_TYPE,
    beam_size: int = 5,
    vad_filter: bool = True,
) -> None:
    """
    Transcribe an audio/video file and write an SRT.
    """
    media_path = Path(media_path).resolve()
    if not media_path.exists():
        raise FileNotFoundError(f"Media not found: {media_path}")

    if not _has_ffmpeg():
        raise RuntimeError("ffmpeg is required but not found in PATH.")

    output_srt = Path(output_srt)
    output_srt.parent.mkdir(parents=True, exist_ok=True)

    # 1. Determine if we need audio extraction
    audio_file: Path = media_path
    temp_audio = None
    try:
        if _is_video_file(media_path):
            temp_audio = Path(tempfile.gettempdir()) / f"srt_engine_{media_path.stem}.wav"
            audio_file = extract_audio(media_path, temp_audio)

        # 2. Load model
        print(f"[INFO] Loading Whisper model: {model_path}")
        print(f"[INFO] Device: {device} | Compute: {compute_type}")
        model = WhisperModel(model_path, device=device, compute_type=compute_type)

        # 3. Estimate duration for progress reporting
        total_dur = _get_media_duration(audio_file)
        reporter = ProgressReporter(total_dur)

        # 4. Transcribe with word timestamps
        print(f"[INFO] Transcribing: {audio_file.name}")
        segments_gen, info = model.transcribe(
            str(audio_file),
            language=language,
            beam_size=beam_size,
            word_timestamps=True,
            vad_filter=vad_filter,
            condition_on_previous_text=True,
        )

        detected_lang = info.language
        detected_prob = info.language_probability
        print(f"[INFO] Detected language: {detected_lang} (confidence={detected_prob:.2%})")
        if language and detected_lang != language:
            print(f"[WARN] Detected language ({detected_lang}) differs from requested ({language})")

        # 5. Progress callback wrapper
        def _progress_segments():
            last_time = 0.0
            for seg in segments_gen:
                # seg.end is in seconds
                reporter.update(seg.end)
                last_time = seg.end
                yield seg
            reporter.update(last_time if last_time else total_dur)

        # 6. Sentence-aware merge
        merged = _merge_word_segments(_progress_segments())

        # 7. Write SRT
        print(f"[INFO] Writing SRT → {output_srt}")
        with open(output_srt, "w", encoding="utf-8") as f:
            for idx, (start, end, text) in enumerate(merged, start=1):
                f.write(f"{idx}\n")
                f.write(f"{_format_time(start)} --> {_format_time(end)}\n")
                f.write(f"{text}\n\n")

        print(f"[DONE] SRT written with {len(merged)} segments.")

    finally:
        if temp_audio and temp_audio.exists():
            try:
                temp_audio.unlink()
            except Exception as e:
                print(f"[WARN] Could not remove temp audio: {e}")


# ── CLI ──────────────────────────────────────────────────────────────────────

def _build_argparser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="SRT Generation Engine — transcribe audio/video to sentence-level SRT subtitles",
    )
    parser.add_argument("input", help="Input media file (audio or video)")
    parser.add_argument("-o", "--output", help="Output SRT file (default: <input>.srt)")
    parser.add_argument("--lang", default=None, help="Language code override (e.g., en, ro, fr)")
    parser.add_argument("--model", default=MODEL_PATH, help="Path to faster-whisper model directory")
    parser.add_argument("--device", default=DEVICE, help="Compute device (cpu / cuda)")
    parser.add_argument("--compute", default=COMPUTE_TYPE, help="Compute type (int8, float16, ...)")
    parser.add_argument("--beam", type=int, default=5, help="Beam size for decoding")
    parser.add_argument("--no-vad", action="store_true", help="Disable VAD filter")
    parser.add_argument("--max-dur", type=float, default=MAX_SEGMENT_DURATION, help="Max segment duration (s)")
    parser.add_argument("--max-chars", type=int, default=MAX_SEGMENT_CHARS, help="Max segment chars")
    return parser


def main():
    parser = _build_argparser()
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    output_path = Path(args.output) if args.output else input_path.with_suffix(".srt")

    # Apply CLI overrides to constants
    global MAX_SEGMENT_DURATION, MAX_SEGMENT_CHARS
    MAX_SEGMENT_DURATION = args.max_dur
    MAX_SEGMENT_CHARS = args.max_chars

    transcribe(
        media_path=input_path,
        output_srt=output_path,
        model_path=args.model,
        language=args.lang,
        device=args.device,
        compute_type=args.compute,
        beam_size=args.beam,
        vad_filter=not args.no_vad,
    )


if __name__ == "__main__":
    main()
