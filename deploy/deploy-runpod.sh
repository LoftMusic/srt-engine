#!/usr/bin/env bash
# =============================================================================
# Deploy Script for SRT Engine to RunPod Serverless
# =============================================================================
# Usage:
#   ./deploy-runpod.sh [build|push|deploy|all]
#
# Requirements:
#   - Docker (with docker buildx for multi-platform)
#   - runpodctl or RunPod API key
# =============================================================================

set -euo pipefail

# ── Configuration ──────────────────────────────────────────────────────────────
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_NAME="srt-engine"
DOCKER_USERNAME="${DOCKER_USERNAME:-edy}"
IMAGE_TAG="${IMAGE_TAG:-latest}"
FULL_IMAGE="${DOCKER_USERNAME}/${PROJECT_NAME}:${IMAGE_TAG}"
PLATFORM="${PLATFORM:-linux/amd64}"

# RunPod API (optional — for automated endpoint creation)
RUNPOD_API_KEY="${RUNPOD_API_KEY:-}"
RUNPOD_TEMPLATE_ID="${RUNPOD_TEMPLATE_ID:-}"
ENDPOINT_NAME="${ENDPOINT_NAME:-srt-engine}"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ── Helpers ──────────────────────────────────────────────────────────────────

log_info()  { echo -e "${BLUE}[INFO]${NC} $*"; }
log_warn()  { echo -e "${YELLOW}[WARN]${NC} $*"; }
log_error() { echo -e "${RED}[ERROR]${NC} $*"; }
log_success(){ echo -e "${GREEN}[OK]${NC} $*"; }

check_command() {
    if ! command -v "$1" &> /dev/null; then
        log_error "$1 is not installed. Please install it first."
        exit 1
    fi
    log_success "$1 found"
}

retry() {
    local n=1
    local max=3
    local delay=5
    while true; do
        "$@" && break || {
            if [[ $n -lt $max ]]; then
                log_warn "Command failed. Attempt $n/$max. Retrying in ${delay}s..."
                sleep $delay
                n=$((n+1))
            else
                log_error "Command failed after $max attempts."
                return 1
            fi
        }
    done
}

# ── Phase Checks ──────────────────────────────────────────────────────────────

check_prerequisites() {
    log_info "Checking prerequisites..."
    check_command docker

    # Check if docker buildx is available
    if docker buildx version &> /dev/null; then
        log_success "docker buildx available"
    else
        log_warn "docker buildx not available. Install for multi-platform builds."
    fi

    # Check if runpodctl is available (optional)
    if command -v runpodctl &> /dev/null; then
        log_success "runpodctl found"
    elif [[ -n "$RUNPOD_API_KEY" ]]; then
        log_success "RUNPOD_API_KEY is set (will use API for endpoint creation)"
    else
        log_warn "Neither runpodctl nor RUNPOD_API_KEY found. Endpoint creation will be manual."
    fi

    # Check if logged into Docker registry
    if docker info &> /dev/null; then
        log_success "Docker daemon is running"
    else
        log_error "Docker daemon is not running"
        exit 1
    fi
}

# ── Build ─────────────────────────────────────────────────────────────────────

build_image() {
    log_info "Building Docker image: ${FULL_IMAGE}"
    log_info "Platform: ${PLATFORM}"
    log_info "Context: ${SCRIPT_DIR}"

    cd "$SCRIPT_DIR"

    # Use buildx if available for multi-platform support
    if docker buildx version &> /dev/null; then
        docker buildx build \
            --platform "$PLATFORM" \
            --tag "$FULL_IMAGE" \
            --build-arg BUILDKIT_INLINE_CACHE=1 \
            --cache-from "type=gha" \
            --load \
            .
    else
        docker build \
            --tag "$FULL_IMAGE" \
            --build-arg BUILDKIT_INLINE_CACHE=1 \
            .
    fi

    log_success "Image built: ${FULL_IMAGE}"
}

# ── Push ──────────────────────────────────────────────────────────────────────

push_image() {
    log_info "Pushing image to registry: ${FULL_IMAGE}"

    # Check if logged in
    if ! docker info 2>/dev/null | grep -q "Username"; then
        log_warn "You may not be logged into Docker Hub. Run: docker login"
        read -rp "Continue anyway? [y/N] " confirm
        [[ "$confirm" =~ ^[Yy]$ ]] || exit 1
    fi

    retry docker push "$FULL_IMAGE"
    log_success "Image pushed: ${FULL_IMAGE}"
}

# ── Deploy ────────────────────────────────────────────────────────────────────

create_endpoint_api() {
    if [[ -z "$RUNPOD_API_KEY" ]]; then
        log_warn "RUNPOD_API_KEY not set. Skipping automated endpoint creation."
        return 1
    fi

    log_info "Creating RunPod endpoint via API..."

    local payload
    payload=$(cat <<EOF
{
    "name": "${ENDPOINT_NAME}",
    "templateId": "${RUNPOD_TEMPLATE_ID}",
    "workersMin": 0,
    "workersMax": 3,
    "idleTimeout": 10,
    "flashBoot": true,
    "env": {
        "WHISPER_MODEL": "large-v3",
        "WHISPER_DEVICE": "cuda",
        "WHISPER_COMPUTE": "float16",
        "CORRECTION_BATCH_SIZE": "12",
        "CORRECTION_MODEL": "qwen3.5:cloud",
        "MAX_FILE_SIZE_MB": "2048",
        "WEBHOOK_TIMEOUT_SECONDS": "60",
        "HEALTH_CHECK_ENABLED": "true"
    }
}
EOF
)

    local response
    response=$(curl -s -X POST \
        "https://api.runpod.io/v2/${RUNPOD_API_KEY}/endpoints" \
        -H "Content-Type: application/json" \
        -d "$payload" 2>/dev/null || echo "{}")

    local endpoint_id
    endpoint_id=$(echo "$response" | jq -r '.id // empty' 2>/dev/null || true)

    if [[ -n "$endpoint_id" && "$endpoint_id" != "null" ]]; then
        log_success "Endpoint created: ${endpoint_id}"
        echo "$endpoint_id" > "${SCRIPT_DIR}/.endpoint_id"
        return 0
    else
        log_error "Failed to create endpoint via API"
        log_error "Response: $response"
        return 1
    fi
}

deploy_endpoint() {
    log_info "Deploying to RunPod..."

    if command -v runpodctl &> /dev/null; then
        log_info "Using runpodctl for deployment..."
        # runpodctl deploy logic would go here if supported
        log_warn "runpodctl deployment not yet implemented. Use RunPod console."
    fi

    create_endpoint_api || true

    log_info "Manual deployment steps:"
    echo ""
    echo "  1. Go to https://www.runpod.io/console/serverless"
    echo "  2. Click 'New Endpoint'"
    echo "  3. Set Image: ${FULL_IMAGE}"
    echo "  4. Set GPU: RTX 4090 (or L40S for better performance)"
    echo "  5. Workers: min 0, max 3"
    echo "  6. Idle Timeout: 10s"
    echo "  7. Enable FlashBoot"
    echo ""
}

# ── Test ──────────────────────────────────────────────────────────────────────

print_test_command() {
    local endpoint_id=""
    if [[ -f "${SCRIPT_DIR}/.endpoint_id" ]]; then
        endpoint_id=$(cat "${SCRIPT_DIR}/.endpoint_id")
    fi

    log_info "Next steps:"
    echo ""

    if [[ -n "$endpoint_id" ]]; then
        echo -e "  ${GREEN}Endpoint ID:${NC} ${endpoint_id}"
        echo -e "  ${GREEN}Endpoint URL:${NC} https://api.runpod.ai/v2/${endpoint_id}/run"
        echo ""
        echo "  Test command:"
        echo ""
        cat <<EOF
  curl -X POST "https://api.runpod.ai/v2/${endpoint_id}/run" \\
    -H "Authorization: Bearer \${RUNPOD_API_KEY}" \\
    -H "Content-Type: application/json" \\
    -d '{
      "input": {
        "video_url": "https://example.com/video.mp4",
        "language": "ro",
        "correct": true,
        "api_url": "http://your-llm-api/v1",
        "api_key": "your-llm-key"
      }
    }'
EOF
    else
        echo "  After creating the endpoint, your test command will be:"
        echo ""
        cat <<EOF
  export ENDPOINT_ID="your-endpoint-id"
  export RUNPOD_API_KEY="your-api-key"

  curl -X POST "https://api.runpod.ai/v2/\${ENDPOINT_ID}/run" \\
    -H "Authorization: Bearer \${RUNPOD_API_KEY}" \\
    -H "Content-Type: application/json" \\
    -d '{
      "input": {
        "video_url": "https://example.com/video.mp4",
        "language": "ro",
        "correct": true,
        "api_url": "http://your-llm-api/v1",
        "api_key": "your-llm-key"
      }
    }'
EOF
    fi

    echo ""
    echo "  Webhook test (optional):"
    echo ""
    cat <<EOF
  curl -X POST "https://api.runpod.ai/v2/\${ENDPOINT_ID}/run" \\
    -H "Authorization: Bearer \${RUNPOD_API_KEY}" \\
    -H "Content-Type: application/json" \\
    -d '{
      "input": {
        "video_url": "https://example.com/video.mp4",
        "language": "ro",
        "webhook_url": "https://your-webhook.com/callback"
      }
    }'
EOF
    echo ""
}

# ── Main ──────────────────────────────────────────────────────────────────────

main() {
    local phase="${1:-all}"

    case "$phase" in
        check)
            check_prerequisites
            ;;
        build)
            check_prerequisites
            build_image
            ;;
        push)
            push_image
            ;;
        deploy)
            deploy_endpoint
            print_test_command
            ;;
        all|*)
            check_prerequisites
            build_image
            push_image
            deploy_endpoint
            print_test_command
            ;;
    esac
}

log_info "SRT Engine Deploy Script"
log_info "========================"
log_info "Image: ${FULL_IMAGE}"
log_info ""

main "$@"
