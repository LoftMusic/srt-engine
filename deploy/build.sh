#!/bin/bash
# Build and deploy SRT Engine to RunPod Serverless

set -e

IMAGE_NAME="${DOCKER_USERNAME:-yourname}/srt-engine"
TAG="${1:-latest}"

echo "Building Docker image..."
docker build -t "$IMAGE_NAME:$TAG" .

echo "Pushing to Docker Hub..."
docker push "$IMAGE_NAME:$TAG"

echo "Done! Image: $IMAGE_NAME:$TAG"
echo ""
echo "Next steps:"
echo "1. Go to https://www.runpod.io/console/serverless"
echo "2. Create new endpoint"
echo "3. Use image: $IMAGE_NAME:$TAG"
echo "4. Select GPU: RTX 4090 or L40S"
echo "5. Set idle timeout: 10 seconds"
echo "6. Deploy!"
