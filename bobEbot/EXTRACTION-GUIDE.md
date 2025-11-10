# Bob-E v4 - Extraction & Quick Start Guide

## 📦 Available Download Formats

Choose one:
- `bobe-v4.tar.gz` (42KB) - Recommended for Linux/Mac
- `bobe-v4.zip` (59KB) - Recommended for Windows

**Both contain the EXACT same files with proper directory structure!**

---

## 🗂️ What You'll Get After Extraction

```
bobe-v4/                              ← Main directory
├── app.py                            ← Start here: python app.py web
├── requirements.txt                  ← Install first: pip install -r requirements.txt
├── templates/
│   └── index.html                    ← Web interface
├── static/
│   └── images/                       ← Empty (ready for logos)
├── helm/                             ← Kubernetes deployment
│   ├── Chart.yaml
│   ├── values.yaml
│   └── templates/
│       └── *.yaml                    ← K8s manifests
└── *.md, *.txt                       ← Documentation & config files
```

**Total:** 34 files in 5 directories

---

## 🚀 Extraction Commands

### Linux/Mac (tar.gz):
```bash
# Extract
tar -xzf bobe-v4.tar.gz

# Navigate
cd bobe-v4

# Verify structure
ls -la
# Should see: app.py, templates/, helm/, *.md, etc.
```

### Windows (zip):
```cmd
REM Extract using Windows Explorer (right-click > Extract All)
REM Or use PowerShell:
Expand-Archive -Path bobe-v4.zip -DestinationPath .

REM Navigate
cd bobe-v4

REM Verify structure
dir
```

### Linux/Mac (zip alternative):
```bash
# Extract
unzip bobe-v4.zip

# Navigate
cd bobe-v4
```

---

## ✅ Verify Extraction (Quick Check)

After extraction, run this to verify structure:

```bash
cd bobe-v4

# Check for critical directories
ls templates/index.html          # Should exist
ls helm/Chart.yaml               # Should exist
ls helm/templates/deployment.yaml # Should exist

# Count files (should be 34 total)
find . -type f | wc -l
```

---

## 🏃 Quick Start (5 Steps)

```bash
# 1. Extract archive
tar -xzf bobe-v4.tar.gz  # or unzip bobe-v4.zip
cd bobe-v4

# 2. Create Python virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Configure environment
export OLLAMA_URL="http://localhost:11434"
export OLLAMA_MODEL="llama3.2"
export SYSTEM_PROMPT_FILE="bobe-persona.txt"

# 5. Start Bob-E
python app.py web

# 6. Open browser to http://localhost:5000
```

---

## 📖 Documentation Reading Order

Once extracted, read these in order:

1. **START-HERE.md** - Overall introduction
2. **DIRECTORY-STRUCTURE.md** - Understand file organization  
3. **VERSION-4-CHANGES.md** - What's new in v4
4. **README.md** - Complete reference documentation
5. **DEMO-SETUP.md** - If doing presentations

---

## 🎯 Common Issues & Solutions

### Issue: "index.html not found"
**Solution:** You're not in the right directory. Make sure you're in `bobe-v4/` root where `app.py` is located.

```bash
# Check current location
pwd
# Should show: .../bobe-v4

# Verify templates exist
ls templates/
# Should show: index.html
```

### Issue: "No such file or directory: requirements.txt"
**Solution:** Same as above - make sure you're in `bobe-v4/` root.

### Issue: "Flask not installed"
**Solution:** Install dependencies first:
```bash
pip install -r requirements.txt
```

### Issue: "Helm chart not found"
**Solution:** Navigate to helm directory:
```bash
cd helm
helm install bobe . -f demo-values.yaml
```

---

## 🐳 Docker Deployment

If you prefer Docker:

```bash
# From bobe-v4/ root directory
cd bobe-v4

# Build image
docker build -t bobe:v4 .

# Run with docker-compose
docker-compose up -d

# Or run directly
docker run -p 5000:5000 \
  -e OLLAMA_URL=http://host.docker.internal:11434 \
  bobe:v4
```

---

## ☸️ Kubernetes Deployment

Using Helm:

```bash
cd bobe-v4

# Install chart
helm install bobe ./helm -f ./helm/demo-values.yaml

# Check deployment
kubectl get pods
kubectl get svc
```

---

## 🔍 File Locations Reference

| File Type | Location | Purpose |
|-----------|----------|---------|
| Main app | `app.py` | Flask application |
| Web UI | `templates/index.html` | Chat interface |
| Dependencies | `requirements.txt` | Python packages |
| Personas | `*.txt` (root) | Bot personalities |
| Documentation | `*.md` (root) | Guides and references |
| Docker | `Dockerfile`, `docker-compose.yaml` | Container setup |
| Helm chart | `helm/Chart.yaml` | Kubernetes metadata |
| Helm values | `helm/*-values.yaml` | Environment configs |
| K8s manifests | `helm/templates/*.yaml` | Deployment configs |

---

## 🎉 You're All Set!

After extraction, your directory structure will be correct and ready to use. The archive preserves the proper Flask and Helm directory layout.

**Next Steps:**
1. Extract the archive
2. Read `START-HERE.md`
3. Follow the Quick Start above
4. Access Bob-E at http://localhost:5000

Enjoy! 🤖
