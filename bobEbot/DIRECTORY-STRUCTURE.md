# Bob-E v4 - Directory Structure

## Complete Directory Tree

```
bobe-v4/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Container build file
├── docker-compose.yaml             # Docker Compose configuration
├── build.sh                        # Build automation script
│
├── bobby-persona.txt               # Bob-E SRE persona
├── bobe-persona.txt                # Bob-E enterprise demo persona
├── demo-script-knowledge.txt       # Demo knowledge base
├── kubernetes-knowledge.txt        # Kubernetes knowledge base
├── sre-knowledge.txt               # SRE best practices knowledge base
│
├── README.md                       # Main documentation
├── START-HERE.md                   # Quick start guide
├── VERSION-4-CHANGES.md            # v4 changelog
├── DEMO-SETUP.md                   # Demo setup instructions
├── PRESENTATION-NOTES.md           # Presentation guidance
├── BOB-E-REBRANDING.md            # Rebranding details
├── CHANGES.md                      # Technical changes
├── CODE_CHANGES.md                 # Code-level changes
├── PACKAGE-MANIFEST.md             # Package contents
├── DIRECTORY-STRUCTURE.md          # This file
│
├── templates/                      # Flask templates directory
│   └── index.html                  # Web interface HTML
│
├── static/                         # Flask static files directory
│   └── images/                     # Company logos, etc. (empty)
│
└── helm/                           # Helm chart for Kubernetes
    ├── Chart.yaml                  # Chart metadata
    ├── values.yaml                 # Default values
    ├── demo-values.yaml            # Demo environment values
    ├── dev-values.yaml             # Dev environment values
    ├── prod-values.yaml            # Production environment values
    ├── fleet.yaml                  # Rancher Fleet deployment
    │
    └── templates/                  # Helm templates
        ├── _helpers.tpl            # Template helpers
        ├── deployment.yaml         # Kubernetes Deployment
        ├── service.yaml            # Kubernetes Service
        ├── serviceaccount.yaml     # Service Account
        ├── ingress.yaml            # Ingress configuration
        ├── configmap.yaml          # ConfigMap
        ├── hpa.yaml                # Horizontal Pod Autoscaler
        └── pvc.yaml                # Persistent Volume Claim
```

---

## Directory Breakdown

### Root Level (`/`)
**Purpose:** Main application files and documentation

**Key Files:**
- `app.py` - Flask web server (runs on port 5000)
- `requirements.txt` - Python dependencies (Flask, requests)
- `Dockerfile` - For containerized deployment
- `docker-compose.yaml` - Local Docker setup
- `build.sh` - Automated build script

**Persona Files:**
- `bobby-persona.txt` - Standard SRE assistant persona
- `bobe-persona.txt` - Enterprise demo persona (with SUSE products)
- `*-knowledge.txt` - Knowledge base files for different domains

**Documentation:**
- All `.md` files for setup, usage, and reference

---

### `/templates/`
**Purpose:** Flask HTML templates (rendered by Flask)

**Why Separate?**
- Flask's `render_template()` function expects templates here
- Keeps HTML separate from Python code
- Standard Flask convention

**Files:**
- `index.html` - Main chat interface with SUSE font

---

### `/static/`
**Purpose:** Static assets (CSS, JS, images) served directly by Flask

**Subdirectories:**
- `/static/images/` - Company logos, icons, etc.

**Note:** Currently empty, but structured for future assets

---

### `/helm/`
**Purpose:** Kubernetes Helm chart for deployment

**Chart Files:**
- `Chart.yaml` - Chart metadata (name, version, description)
- `values.yaml` - Default configuration values
- `demo-values.yaml` - Demo/staging environment overrides
- `dev-values.yaml` - Development environment overrides
- `prod-values.yaml` - Production environment overrides
- `fleet.yaml` - Rancher Fleet GitOps deployment

---

### `/helm/templates/`
**Purpose:** Kubernetes manifest templates

**Resource Files:**
- `_helpers.tpl` - Reusable template functions
- `deployment.yaml` - Pod deployment configuration
- `service.yaml` - Kubernetes Service (ClusterIP/LoadBalancer)
- `serviceaccount.yaml` - Service account for pod
- `ingress.yaml` - Ingress/route configuration
- `configmap.yaml` - Configuration data
- `hpa.yaml` - Auto-scaling configuration
- `pvc.yaml` - Persistent storage claim

---

## Installation Commands

### From Structured Directory:

```bash
# 1. Extract/navigate to bobe-v4 directory
cd bobe-v4

# 2. Create Python virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment (optional)
export OLLAMA_URL="http://localhost:11434"
export OLLAMA_MODEL="llama3.2"
export SYSTEM_PROMPT_FILE="bobe-persona.txt"
export KNOWLEDGE_BASE_FILE="demo-script-knowledge.txt"

# 5. Run Flask app
python app.py web

# 6. Access at http://localhost:5000
```

---

## Deployment Options

### Local Development
```bash
cd bobe-v4
python app.py web
```

### Docker
```bash
cd bobe-v4
docker-compose up -d
```

### Kubernetes (Helm)
```bash
cd bobe-v4
helm install bobe ./helm -f ./helm/demo-values.yaml
```

### Kubernetes (kubectl)
```bash
cd bobe-v4/helm/templates
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f ingress.yaml
```

---

## File Count Summary

- **Root level:** 19 files (app, docs, configs, personas)
- **templates/:** 1 file (index.html)
- **static/:** 0 files (ready for future assets)
- **helm/:** 6 files (chart configs)
- **helm/templates/:** 8 files (Kubernetes manifests)
- **Total:** 34 files across 5 directories

---

## Why This Structure?

1. **Flask Convention:** Templates and static files in standard locations
2. **Helm Best Practice:** Chart files separated from application code
3. **Clean Separation:** Docs, code, configs, and deployment in logical groups
4. **Easy Navigation:** Related files grouped together
5. **Tool Compatibility:** Works with Flask, Docker, Helm, and IDEs out-of-the-box

---

## Common Tasks

### Change Persona
Edit these files at root level:
- `bobby-persona.txt` - SRE personality
- `bobe-persona.txt` - Enterprise demo personality

### Update UI
Edit: `templates/index.html`

### Add Logo
Place in: `static/images/company-logo.png`

### Modify Deployment
Edit: `helm/values.yaml` or `helm/templates/*.yaml`

### Update Knowledge Base
Edit: `demo-script-knowledge.txt` or other `*-knowledge.txt` files

---

## Verification Checklist

After extraction, verify this structure exists:
- [ ] Root has 19 files
- [ ] `templates/` directory exists with `index.html`
- [ ] `static/images/` directory exists (may be empty)
- [ ] `helm/` directory exists with 6 files
- [ ] `helm/templates/` directory exists with 8 files
- [ ] Total of 34 files in correct locations

---

**This structure is production-ready and follows Flask and Helm best practices!** ✅
