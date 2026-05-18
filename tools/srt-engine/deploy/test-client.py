#!/usr/bin/env python3
"""
Test client for SRT Engine Serverless API
Usage: python test-client.py https://video-url.mp4 [language]
"""

import sys
import json
import time
import requests

# Your RunPod endpoint
ENDPOINT_ID = "YOUR_ENDPOINT_ID"
API_KEY = "YOUR_API_KEY"

URL = f"https://api.runpod.ai/v2/{ENDPOINT_ID}/run"


def submit_job(video_url: str, language: str = "auto", correct: bool = False):
    payload = {
        "input": {
            "video_url": video_url,
            "language": language,
            "correct": correct,
        }
    }

    print(f"Submitting job...")
    start = time.time()

    r = requests.post(
        URL,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json=payload,
        timeout=300,
    )
    r.raise_for_status()

    result = r.json()
    job_id = result.get("id")
    print(f"Job ID: {job_id}")

    # Poll for result
    while True:
        status_r = requests.get(
            f"https://api.runpod.ai/v2/{ENDPOINT_ID}/status/{job_id}",
            headers={"Authorization": f"Bearer {API_KEY}"},
        )
        status = status_r.json()

        if status.get("status") in ["COMPLETED", "FAILED"]:
            break

        print(f"  Status: {status.get('status')}...")
        time.sleep(5)

    elapsed = time.time() - start
    print(f"Done in {elapsed:.1f}s")

    output = status.get("output", {})
    if output.get("success"):
        print(f"\nLanguage: {output['language']}")
        print(f"Segments: {output['segments']}")
        print(f"Duration: {output['duration_seconds']}s")
        print(f"\n--- SRT ---\n")
        print(output["srt"][:500] + "...")
        return output["srt"]
    else:
        print(f"Error: {output.get('error')}")
        return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test-client.py <video-url> [language]")
        sys.exit(1)

    video = sys.argv[1]
    lang = sys.argv[2] if len(sys.argv) > 2 else "auto"

    srt = submit_job(video, lang)

    if srt:
        with open("output.srt", "w", encoding="utf-8") as f:
            f.write(srt)
        print("\nSaved to output.srt")
