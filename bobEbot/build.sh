#!/bin/bash
set -e

# AI Chat Client Build and Deployment Script for Rancher Prime
# This script builds the container image and deploys using Helm

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_NAME="ollama-chat"
REGISTRY=${REGISTRY:-"localhost:5000"}
TAG=${TAG:-"latest"}
NAMESPACE=${NAMESPACE:-"ai-chat"}

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

function log() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

function warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

function error() {
    echo -e "${RED}[ERROR]${NC} $1"
    exit 1
}

function usage() {
    echo "Usage: $0 [COMMAND] [OPTIONS]"
    echo ""
    echo "Commands:"
    echo "  build                 Build the container image"
    echo "  push                  Push image to registry"
    echo "  install               Install/upgrade with Helm"
    echo "  uninstall            Uninstall from Kubernetes"
    echo "  test-cli             Test CLI interface locally"
    echo "  test-web             Test web interface locally"
    echo "  deploy-fleet         Deploy using Fleet for multi-cluster"
    echo "  all                   Build, push, and install"
    echo ""
    echo "Environment Variables:"
    echo "  REGISTRY             Container registry (default: localhost:5000)"
    echo "  TAG                  Image tag (default: latest)"
    echo "  NAMESPACE            Kubernetes namespace (default: ai-chat)"
    echo "  OLLAMA_URL          Ollama service URL"
    echo "  OLLAMA_MODEL        Ollama model name (default: llama3.2)"
    echo "  CONTEXT_FILE        Path to context file for knowledge injection"
    echo ""
    echo "Examples:"
    echo "  $0 build                                    # Build image"
    echo "  $0 test-cli --url http://node:30434         # Test CLI"
    echo "  REGISTRY=harbor.example.com/ai $0 all       # Build and deploy to Harbor"
}

function check_dependencies() {
    local deps=("docker" "kubectl" "helm")
    for dep in "${deps[@]}"; do
        if ! command -v "$dep" &> /dev/null; then
            error "$dep is required but not installed"
        fi
    done
}

function build_image() {
    log "Building container image: ${REGISTRY}/${APP_NAME}:${TAG}"
    cd "$SCRIPT_DIR"
    
    # Copy source files to build context
    rm -rf build/
    mkdir -p build
    cp -r src/* build/
    cp Dockerfile build/
    
    docker build -t "${REGISTRY}/${APP_NAME}:${TAG}" build/
    log "Image built successfully"
}

function push_image() {
    log "Pushing image to registry: ${REGISTRY}/${APP_NAME}:${TAG}"
    docker push "${REGISTRY}/${APP_NAME}:${TAG}"
    log "Image pushed successfully"
}

function install_helm() {
    log "Installing/upgrading with Helm in namespace: ${NAMESPACE}"
    
    # Create namespace if it doesn't exist
    kubectl create namespace "${NAMESPACE}" --dry-run=client -o yaml | kubectl apply -f -
    
    # Prepare Helm values
    local values_file="/tmp/${APP_NAME}-values.yaml"
    cat > "${values_file}" <<EOF
image:
  repository: ${REGISTRY}/${APP_NAME}
  tag: ${TAG}

ollama:
  url: ${OLLAMA_URL:-"http://ollama-service:11434"}
  model: ${OLLAMA_MODEL:-"llama3.2"}

ingress:
  enabled: true
  className: "nginx"
  hosts:
    - host: ${APP_NAME}.local
      paths:
        - path: /
          pathType: Prefix

context:
  enabled: ${CONTEXT_ENABLED:-false}
EOF

    # Add context configuration if file provided
    if [[ -n "${CONTEXT_FILE}" && -f "${CONTEXT_FILE}" ]]; then
        log "Adding context from: ${CONTEXT_FILE}"
        echo "  inlineContent: |" >> "${values_file}"
        sed 's/^/    /' "${CONTEXT_FILE}" >> "${values_file}"
        sed -i 's/enabled: false/enabled: true/' "${values_file}"
    fi
    
    helm upgrade --install "${APP_NAME}" \
        "${SCRIPT_DIR}/helm-chart/ollama-chat" \
        --namespace "${NAMESPACE}" \
        --values "${values_file}" \
        --wait
    
    log "Helm deployment completed"
    
    # Show access information
    echo ""
    log "Application deployed successfully!"
    echo "Access the application:"
    echo "  kubectl port-forward -n ${NAMESPACE} svc/${APP_NAME} 8080:80"
    echo "  Then open: http://localhost:8080"
    echo ""
    echo "Or configure ingress and access via: http://${APP_NAME}.local"
}

function uninstall_helm() {
    log "Uninstalling ${APP_NAME} from namespace: ${NAMESPACE}"
    helm uninstall "${APP_NAME}" --namespace "${NAMESPACE}" || true
    kubectl delete namespace "${NAMESPACE}" || true
    log "Uninstallation completed"
}

function test_cli() {
    log "Testing CLI interface locally"
    cd "$SCRIPT_DIR/src"
    
    # Set up Python virtual environment if needed
    if [[ ! -d "venv" ]]; then
        python3 -m venv venv
        source venv/bin/activate
        pip install -r requirements.txt
    else
        source venv/bin/activate
    fi
    
    # Run CLI with provided arguments
    python app.py "$@"
}

function test_web() {
    log "Starting web interface locally"
    cd "$SCRIPT_DIR/src"
    
    # Set up Python virtual environment if needed
    if [[ ! -d "venv" ]]; then
        python3 -m venv venv
        source venv/bin/activate
        pip install -r requirements.txt
    else
        source venv/bin/activate
    fi
    
    export HOST=${HOST:-"0.0.0.0"}
    export PORT=${PORT:-"5000"}
    export OLLAMA_URL=${OLLAMA_URL:-"http://localhost:11434"}
    export OLLAMA_MODEL=${OLLAMA_MODEL:-"llama3.2"}
    export CONTEXT_FILE=${CONTEXT_FILE}
    
    log "Starting web server at http://${HOST}:${PORT}"
    python app.py web
}

function deploy_fleet() {
    log "Deploying with Rancher Fleet"
    
    if ! kubectl get namespace fleet-default &>/dev/null; then
        error "Fleet not found. Make sure Rancher Fleet is installed."
    fi
    
    kubectl apply -f "${SCRIPT_DIR}/fleet.yaml"
    log "Fleet deployment submitted. Check Rancher UI for status."
}

# Main script logic
case "${1:-}" in
    "build")
        check_dependencies
        build_image
        ;;
    "push")
        check_dependencies
        push_image
        ;;
    "install")
        check_dependencies
        install_helm
        ;;
    "uninstall")
        check_dependencies
        uninstall_helm
        ;;
    "test-cli")
        shift
        test_cli "$@"
        ;;
    "test-web")
        test_web
        ;;
    "deploy-fleet")
        check_dependencies
        deploy_fleet
        ;;
    "all")
        check_dependencies
        build_image
        push_image
        install_helm
        ;;
    "help"|"--help"|"-h"|"")
        usage
        ;;
    *)
        error "Unknown command: $1. Use '$0 help' for usage information."
        ;;
esac
