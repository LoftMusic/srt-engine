# SRT Engine

AI-powered subtitle generator with sentence-aware segmentation and LLM correction. Romanian diacritics, grammar fixes, and multi-language support.

## Features

- **Sentence-aware segmentation** — Merges Whisper word-level timestamps into natural sentence boundaries
- **LLM correction** — Cross-subtitle context awareness for punctuation, capitalization, and grammar
- **Romanian-optimized** — Auto-corrects diacritics (ș, ț, ă, â, î) and filler removal
- **99+ languages** — Any language Whisper supports
- **Multiple outputs** — SRT, VTT, TXT

## Quick Start

### Local Usage

```bash
# Install dependencies
pip install -r requirements.txt

# Transcribe a video
python srt_engine.py "video.mp4" --lang ro

# Transcription only (skip LLM correction)
python srt_engine.py "video.mp4" --no-correct

# Correct existing SRT
python srt_engine.py "raw.srt" --correct-only -o "fixed.srt"
```

### Deploy to RunPod Serverless

```bash
cd deploy
./deploy-runpod.sh all
```

See [deploy/README-DEPLOY.md](deploy/README-DEPLOY.md) for full instructions.

## Pricing (for your clients)

| Plan | Price | Includes |
|------|-------|----------|
| Pay-as-you-go | **$0.10/min** | No commitment, billed per video |
| Pro Monthly | **$15/mo** | 300 min included, priority queue |
| Enterprise | Contact us | Unlimited, API access, dedicated support |

## Architecture

```
Video Upload → [FFmpeg] → Audio Extraction → [Whisper large-v3] → 
Sentence Merge → [LLM Correction] → Clean SRT
```

## Files

| File | Purpose |
|------|---------|
| `srt_engine.py` | Main CLI — orchestrates full pipeline |
| `transcribe.py` | Whisper transcription with sentence merging |
| `correct_srt.py` | LLM-based SRT correction |
| `landing/` | Landing page (HTML/CSS/JS) |
| `deploy/` | RunPod serverless deployment files |

## License

MIT
