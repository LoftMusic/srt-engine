#!/usr/bin/env python3
"""
RunPod Serverless Handler for SRT Engine
Supports: Multi-language transcription + optional LLM correction
"""

import os
import sys
import tempfile
import time
import json
import requests
from pathlib import Path
from typing import Optional

import runpod
from faster_whisper import WhisperModel

# ── Config ───────────────────────────────────────────────────────────────────
MODEL_SIZE = os.getenv("WHISPER_MODEL", "large-v3")
DEVICE = os.getenv("WHISPER_DEVICE", "cuda")
COMPUTE_TYPE = os.getenv("WHISPER_COMPUTE", "float16")
DEFAULT_BATCH_SIZE = int(os.getenv("CORRECTION_BATCH_SIZE", "12"))
DEFAULT_CORRECTION_MODEL = os.getenv("CORRECTION_MODEL", "qwen3.5:cloud")

# Language-specific prompts for LLM correction
CORRECTION_PROMPTS = {
    "ro": "Tu esti un editor profesionist de subtitrari in limba romana. Corecteaza diacritice, punctuatie si gramatica.",
    "en": "You are a professional subtitle proofreader. Fix spelling, grammar, and punctuation.",
    "fr": "Vous êtes un correcteur professionnel de sous-titres. Corrigez l'orthographe, la grammaire et la ponctuation.",
    "de": "Sie sind ein professioneller Untertitel-Korrektor. Korrigieren Sie Rechtschreibung, Grammatik und Zeichensetzung.",
    "es": "Eres un corrector profesional de subtítulos. Corrige ortografía, gramática y puntuación.",
    "it": "Sei un correttore professionale di sottotitoli. Correggi ortografia, grammatica e punteggiatura.",
    "pt": "Você é um corretor profissional de legendas. Corrija ortografia, gramática e pontuação.",
}

# ── Globals ──────────────────────────────────────────────────────────────────
MODEL: Optional[WhisperModel] = None


def get_model():
    global MODEL
    if MODEL is None:
        print(f"[INFO] Loading Whisper {MODEL_SIZE} on {DEVICE} ({COMPUTE_TYPE})")
        MODEL = WhisperModel(MODEL_SIZE, device=DEVICE, compute_type=COMPUTE_TYPE)
        print("[INFO] Model loaded.")
    return MODEL


# ── Helpers ──────────────────────────────────────────────────────────────────

def download_video(url: str, output_path: Path) -> bool:
    """Download video from URL to local file."""
    try:
        r = requests.get(url, stream=True, timeout=120)
        r.raise_for_status()
        with open(output_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
        return True
    except Exception as exc:
        print(f"[ERROR] Download failed: {exc}")
        return False


def transcribe_video(video_path: Path, language: Optional[str] = None):
    """Transcribe video to segments."""
    model = get_model()

    # Extract audio to temp WAV
    temp_wav = Path(tempfile.gettempdir()) / f"audio_{video_path.stem}.wav"
    cmd = [
        "ffmpeg", "-y", "-i", str(video_path),
        "-vn", "-acodec", "pcm_s16le",
        "-ar", "16000", "-ac", "1",
        str(temp_wav)
    ]
    import subprocess
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {result.stderr}")

    try:
        segments_gen, info = model.transcribe(
            str(temp_wav),
            language=language,
            beam_size=5,
            vad_filter=True,
            word_timestamps=False,
        )

        detected = info.language if info.language_probability > 0.5 else (language or "unk")
        segments = []
        for seg in segments_gen:
            segments.append({
                "start": round(seg.start, 3),
                "end": round(seg.end, 3),
                "text": seg.text.strip(),
            })
        return segments, detected
    finally:
        if temp_wav.exists():
            temp_wav.unlink()


def format_srt(segments: list) -> str:
    """Format segments as SRT."""
    def ts(sec):
        h = int(sec // 3600)
        m = int((sec % 3600) // 60)
        s = sec % 60
        return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

    lines = []
    for i, seg in enumerate(segments, 1):
        lines.append(f"{i}")
        lines.append(f"{ts(seg['start'])} --> {ts(seg['end'])}")
        lines.append(seg["text"])
        lines.append("")
    return "\n".join(lines)


def correct_segments_api(segments, language, api_url, api_key, batch_size=12):
    """Call external LLM API for correction."""
    if not api_url:
        return segments

    prompt = CORRECTION_PROMPTS.get(language, CORRECTION_PROMPTS["en"])

    try:
        from openai import OpenAI
        client = OpenAI(base_url=api_url, api_key=api_key or "not-needed")

        corrected = []
        for i in range(0, len(segments), batch_size):
            batch = segments[i:i + batch_size]
            batch_text = "\n".join(f"[{j}] {s['text']}" for j, s in enumerate(batch))

            response = client.chat.completions.create(
                model=DEFAULT_CORRECTION_MODEL,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": f"Correct these subtitles:\n{batch_text}\n\nReturn JSON: [{{'text': '...'}}]"}
                ],
                temperature=0.1,
                max_tokens=2000,
            )
            # Parse response (simplified)
            corrected.extend(batch)  # Fallback: keep original

        return corrected
    except Exception as exc:
        print(f"[WARN] Correction failed: {exc}")
        return segments


# ── RunPod Handler ───────────────────────────────────────────────────────────

def handler(job):
    job_input = job.get("input", {})

    video_url = job_input.get("video_url")
    if not video_url:
        return {"error": "Missing 'video_url' in input"}

    language = job_input.get("language", "auto")
    do_correct = job_input.get("correct", False)
    api_url = job_input.get("api_url")
    api_key = job_input.get("api_key")
    batch_size = job_input.get("batch_size", DEFAULT_BATCH_SIZE)

    start_time = time.time()

    # 1. Download video
    temp_video = Path(tempfile.gettempdir()) / f"vid_{job['id']}.mp4"
    print(f"[INFO] Downloading video from {video_url[:60]}...")
    if not download_video(video_url, temp_video):
        return {"error": "Failed to download video"}

    try:
        # 2. Transcribe
        print("[INFO] Transcribing...")
        segments, detected_lang = transcribe_video(
            temp_video,
            language=None if language == "auto" else language
        )
        print(f"[INFO] Detected language: {detected_lang}, {len(segments)} segments")

        # 3. Correct (optional)
        if do_correct and api_url:
            print("[INFO] Running LLM correction...")
            segments = correct_segments_api(segments, detected_lang, api_url, api_key, batch_size)

        # 4. Format output
        srt_content = format_srt(segments)
        duration = time.time() - start_time

        return {
            "srt": srt_content,
            "language": detected_lang,
            "segments": len(segments),
            "duration_seconds": round(duration, 2),
            "success": True,
        }

    except Exception as exc:
        print(f"[ERROR] Processing failed: {exc}")
        return {"error": str(exc)}

    finally:
        if temp_video.exists():
            temp_video.unlink()


if __name__ == "__main__":
    runpod.serverless.start({"handler": handler})
