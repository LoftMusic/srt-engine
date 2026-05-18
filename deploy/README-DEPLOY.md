# SRT Engine - Serverless Deploy Guide

Deploy the SRT Engine to RunPod Serverless for on-demand GPU transcription.

## Architecture

```
Client Upload → Cloudflare R2 (storage)
                     ↓
            API Request to RunPod
                     ↓
        [GPU spins up ~20 sec]
                     ↓
            Download + Transcribe
                     ↓
            [GPU spins down]
                     ↓
            Return SRT
```

**Cost**: $0.00031/sec (RTX 4090) or $0.00053/sec (L40S) — only when processing.

## Supported Languages

Any language Whisper supports:
- `ro` — Romanian (with diacritics correction)
- `en` — English
- `fr` — French
- `de` — German
- `es` — Spanish
- `it` — Italian
- `pt` — Portuguese
- `auto` — Auto-detect

## Quick Deploy

### 1. Build Docker Image

```bash
cd deploy
export DOCKER_USERNAME=yourname
docker build -t $DOCKER_USERNAME/srt-engine:latest .
docker push $DOCKER_USERNAME/srt-engine:latest
```

### 2. Create RunPod Endpoint

1. Go to [RunPod Console](https://www.runpod.io/console/serverless)
2. Click **New Endpoint**
3. **Container Image**: `yourname/srt-engine:latest`
4. **GPU**: Select based on budget:

| GPU | Cost/sec | Best For |
|-----|----------|----------|
| RTX 4090 | $0.00031 | Budget, small videos |
| L40S | $0.00053 | Best quality/speed balance |
| A100 | $0.00076 | Always available |

5. **Workers**: 1-3 (scales with demand)
6. **Idle Timeout**: 10 sec (saves money)
7. **FlashBoot**: Enable (faster cold starts)
8. Click **Deploy**

### 3. Test the API

```bash
# Get your RunPod endpoint URL from console
ENDPOINT="https://api.runpod.ai/v2/YOUR_ENDPOINT_ID/run"
API_KEY="your_runpod_api_key"

curl -X POST "$ENDPOINT" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "input": {
      "video_url": "https://your-cdn.com/video.mp4",
      "language": "ro",
      "correct": true,
      "api_url": "http://your-llm-endpoint/v1",
      "api_key": "your-llm-key"
    }
  }'
```

## API Input Format

```json
{
  "input": {
    "video_url": "https://...",      // Required: video URL
    "language": "ro",                // Optional: "auto", "ro", "en", etc.
    "correct": true,                  // Optional: run LLM correction
    "api_url": "http://.../v1",       // Optional: LLM API endpoint
    "api_key": "...",                 // Optional: LLM API key
    "batch_size": 12                  // Optional: correction batch size
  }
}
```

## API Output Format

```json
{
  "srt": "1\n00:00:01,000 --> 00:00:03,000\nHello world\n\n...",
  "language": "ro",
  "segments": 10,
  "duration_seconds": 45.2,
  "success": true
}
```

## Pricing Calculator

| Video Length | GPU | Processing Time | Cost |
|-------------|-----|-------------------|------|
| 1 minute | RTX 4090 | ~10 sec | $0.003 |
| 5 minutes | RTX 4090 | ~30 sec | $0.009 |
| 10 minutes | L40S | ~60 sec | $0.032 |
| 30 minutes | L40S | ~3 min | $0.095 |
| 1 hour | A100 | ~6 min | $0.274 |

## Client Pricing Recommendation

| Your Cost | Client Price | Margin |
|-----------|-------------|--------|
| $0.003 (1 min) | $0.50 | 99% |
| $0.032 (10 min) | $2.00 | 98% |
| $0.095 (30 min) | $5.00 | 98% |
| $0.274 (1 hour) | $12.00 | 98% |

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `WHISPER_MODEL` | `large-v3` | Model size |
| `WHISPER_DEVICE` | `cuda` | `cuda` or `cpu` |
| `WHISPER_COMPUTE` | `float16` | `float16`, `int8` |
| `CORRECTION_BATCH_SIZE` | `12` | LLM batch size |
| `CORRECTION_MODEL` | `qwen3.5:cloud` | LLM model name |

## Without LLM Correction

If you only need transcription (no LLM correction):

```json
{
  "input": {
    "video_url": "https://...",
    "language": "auto",
    "correct": false
  }
}
```

This skips the LLM API call and returns raw Whisper output.

## Monitoring

RunPod dashboard shows:
- Total requests
- GPU hours used
- Average cold start time
- Error rates

## Scaling

RunPod auto-scales:
- **0 requests**: $0/hour (scales to zero)
- **1 request**: 1 GPU spins up
- **10 concurrent**: 10 GPUs spin up
- **Queue**: Requests wait if all GPUs busy

## Storage Alternative

Instead of `video_url`, you can use presigned URLs from:
- Cloudflare R2 (free 10GB, no egress)
- AWS S3
- Google Cloud Storage
- Any CDN with direct download

## Troubleshooting

**Cold start takes too long**: Enable FlashBoot
**GPU out of memory**: Use L40S (48GB) instead of RTX 4090 (24GB)
**Transcription slow**: Check `language` param — auto-detect adds overhead
**LLM correction fails**: Verify `api_url` and `api_key` are accessible from RunPod
