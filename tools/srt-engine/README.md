# SRT Engine

Production audio/video subtitle generator with sentence-aware transcription and LLM-powered correction.

## Quick Start

```bash
# Full pipeline (video -> transcribe -> correct)
python srt_engine.py "my_video.mp4"

# Transcription only
python srt_engine.py "my_video.mp4" --no-correct

# Correct existing SRT
python srt_engine.py "raw.srt" --correct-only -o "fixed.srt"

# Specify language
python srt_engine.py "video.mp4" --lang ro

# Output as VTT
python srt_engine.py "video.mp4" --format vtt
```

## Drag and Drop (Windows)
Drop a video/audio/SRT file onto `srt-engine.bat`.

## Requirements
- Python 3.10+
- ffmpeg in PATH
- `pip install faster-whisper openai`

## Files
- `srt_engine.py` — Main CLI
- `transcribe.py` — Whisper transcription with sentence merging
- `correct_srt.py` — LLM batch correction with context awareness
- `srt-engine.bat` — Windows drag-and-drop launcher

## Why Better Than Editing Software
| Feature | Editors | SRT Engine |
|---------|---------|------------|
| Segmentation | Fixed time chunks | Sentence-aware |
| Punctuation | Isolated per caption | Cross-subtitle context |
| Capitalization | Always first word | Real sentence starts only |
| Filler removal | None | "um", "ah" auto-cleaned |
| Diacritics | Model-dependent | LLM-corrected |

## License
MIT
