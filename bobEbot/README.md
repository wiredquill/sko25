# Bob-E - Enhanced AI SRE Assistant

Bob-E is an enhanced AI Site Reliability Engineering assistant with separate system prompt and knowledge base architecture, custom SRE-themed interface, and company branding support.

## 🚀 What's New in Enhanced Bob-E

### Enhanced Architecture
- **Separate System Prompt**: Bob-E's personality and expertise definition
- **Knowledge Base**: SRE-specific facts and procedures
- **Company Branding**: Logo support and custom color palette
- **SRE-Themed Design**: Terminal-inspired dark theme perfect for SRE work

### Visual Improvements
- 🎨 **Dark Theme**: SRE/DevOps terminal-inspired color palette
- 🏢 **Company Logo**: Automatic logo display (place PNG in static/images/)
- 🤖 **Bob-E Branding**: "Bob-E - Your AI SRE Assistant" 
- ⚡ **Enhanced UX**: Better animations, status indicators, feature badges

## 📁 File Structure

```
bobe-enhanced/
├── app.py                  # Enhanced Python application
├── requirements.txt        # Dependencies
├── templates/
│   └── index.html         # SRE-themed interface
├── static/images/         # Place company-logo.png here
├── bobe-persona.txt      # Bob-E's system prompt/personality
└── sre-knowledge.txt      # SRE knowledge base
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `OLLAMA_URL` | Ollama endpoint | `http://localhost:11434` |
| `OLLAMA_MODEL` | Model to use | `llama3.2` |
| `SYSTEM_PROMPT_FILE` | Bob-E's persona file | `bobe-persona.txt` |
| `KNOWLEDGE_BASE_FILE` | SRE knowledge file | `sre-knowledge.txt` |
| `CONTEXT_FILE` | Legacy context support | `knowledge.txt` |

### Company Logo
1. Place your company logo as `static/images/company-logo.png`
2. Logo will automatically appear in header if file exists
3. Recommended size: 40px height, any width

## 🚀 Usage

### Command Line Interface

```bash
# Basic usage with enhanced Bob-E
python app.py --url http://your-ollama:11434 --model llama3.2

# With custom persona and knowledge base
python app.py \
  --url http://your-ollama:11434 \
  --system-prompt bobe-persona.txt \
  --knowledge-base sre-knowledge.txt

# Single question mode
python app.py --single --url http://your-ollama:11434
```

### Web Interface

```bash
# Set environment variables
export OLLAMA_URL="http://your-ollama:11434"
export OLLAMA_MODEL="llama3.2"
export SYSTEM_PROMPT_FILE="bobe-persona.txt"
export KNOWLEDGE_BASE_FILE="sre-knowledge.txt"

# Start Bob-E's web interface
python app.py web
```

Access at: http://localhost:5000

### Remote Access
The web interface binds to `0.0.0.0:5000` by default, making it accessible from other hosts:
```
http://your-server-ip:5000
```

## 🎨 Customization

### Color Palette
The SRE theme uses these CSS custom properties (in index.html):
```css
:root {
    --terminal-bg: #0d1117;        /* Dark background */
    --success-green: #238636;      /* Success/healthy status */
    --info-blue: #1f6feb;          /* Info messages */
    --highlight-cyan: #39d0d8;     /* Accent color */
    --bobe-accent: #7c3aed;       /* Bob-E's brand color */
}
```

### Bob-E's Personality
Edit `bobe-persona.txt` to customize:
- Technical expertise areas
- Communication style
- Response approach
- Values and priorities

### Knowledge Base
Edit `sre-knowledge.txt` to include:
- Company-specific procedures
- Infrastructure details
- Emergency contacts
- Standard operating procedures

## 🔍 Bob-E's Enhanced Features

### SRE Expertise
- ☸️ **Kubernetes**: Deep cluster management knowledge
- ⚙️ **Infrastructure**: Automation and IaC best practices
- 📊 **Monitoring**: Observability and alerting strategies
- 🔧 **Troubleshooting**: Systematic problem-solving approach

### UI Features
- **Status Indicators**: Connection and model status
- **Feature Badges**: Visual representation of capabilities
- **Context Awareness**: Shows loaded knowledge base info
- **Responsive Design**: Works on desktop and mobile
- **Terminal Theme**: Familiar environment for SRE work

## 🐳 Container Integration

Bob-E enhanced version works with the existing Docker and Helm infrastructure:

### Docker Environment Variables
```bash
docker run -p 5000:5000 \
  -e OLLAMA_URL="http://host.docker.internal:11434" \
  -e SYSTEM_PROMPT_FILE="/app/bobe-persona.txt" \
  -e KNOWLEDGE_BASE_FILE="/app/sre-knowledge.txt" \
  -v ./bobe-persona.txt:/app/bobe-persona.txt \
  -v ./sre-knowledge.txt:/app/sre-knowledge.txt \
  bobe-enhanced
```

### Helm Chart Values
```yaml
env:
  - name: SYSTEM_PROMPT_FILE
    value: "/app/config/bobe-persona.txt"
  - name: KNOWLEDGE_BASE_FILE  
    value: "/app/config/sre-knowledge.txt"

# Mount knowledge files via ConfigMap
context:
  enabled: true
  configMapName: "bobe-config"
```

## 🎯 Use Cases

### Perfect For:
- **Customer Demos**: Professional SRE-themed interface
- **Internal Tools**: SRE team knowledge sharing
- **Training**: New team member onboarding
- **Documentation**: Interactive knowledge base access

### Demo Script Ideas:
1. **Infrastructure Questions**: "How do I troubleshoot a CrashLoopBackOff?"
2. **Monitoring Setup**: "What metrics should I monitor for a web service?"
3. **Security Best Practices**: "How do I implement RBAC in Kubernetes?"
4. **Incident Response**: "Walk me through post-incident procedures"

## 🔧 Technical Notes

### Architecture Improvements
- **Separation of Concerns**: System prompt vs. knowledge base
- **Better Error Handling**: Enhanced connection and parsing logic
- **Improved Logging**: More detailed status and debugging info
- **Legacy Compatibility**: Maintains support for `CONTEXT_FILE`

### Performance Considerations
- **Streaming Responses**: Real-time message display
- **Connection Pooling**: Efficient Ollama communication
- **Memory Management**: Limited conversation history
- **Responsive UI**: Optimized for various screen sizes

## 🎨 Branding Customization

To fully customize Bob-E for your company:

1. **Replace the logo**: Add `company-logo.png` to `static/images/`
2. **Update the title**: Modify "Bob-E" to your preferred AI assistant name
3. **Customize colors**: Adjust CSS custom properties in `index.html`
4. **Update persona**: Modify `bobe-persona.txt` with your company context
5. **Add knowledge**: Update `sre-knowledge.txt` with company-specific information

Bob-E is designed to be your company's friendly, expert SRE assistant! 🤖⚙️
