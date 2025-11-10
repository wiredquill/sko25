# Code Changes Reference

## index.html Changes

### Change 1: Added SUSE Font Import (Lines 6-9)
```html
<!-- SUSE Font from Google Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=SUSE:wght@100..800&display=swap" rel="stylesheet">
```

### Change 2: Updated Body Font-Family (Line 31)
```css
/* BEFORE */
font-family: 'JetBrains Mono', 'Fira Code', 'Monaco', 'Consolas', monospace;

/* AFTER */
font-family: 'SUSE', 'JetBrains Mono', 'Fira Code', 'Monaco', 'Consolas', sans-serif;
```

## app.py Changes

### Change 1: Added Import Statements (Lines 4-5)
```python
# BEFORE
import os
import sys
import json
import argparse
import requests

# AFTER
import os
import sys
import json
import time      # NEW
import random    # NEW
import argparse
import requests
```

### Change 2: Added Delay in chat_stream Method (Lines 82-87)
```python
def chat_stream(self, user_message, include_history=True):
    """Send message to Ollama and get streaming response"""
    try:
        # Add random delay of 3-5 seconds before processing
        delay = random.uniform(3.0, 5.0)
        logger.info(f"Adding delay of {delay:.2f} seconds before processing response")
        time.sleep(delay)
        
        # Build messages array
        messages = []
        # ... rest of the method continues
```

## How It Works

### Font Loading
1. Browser preconnects to Google Fonts servers for faster loading
2. SUSE font is loaded with variable weights (100-800)
3. CSS applies SUSE as the primary font with fallbacks

### Response Delay
1. User sends a message
2. Backend receives the message
3. Random delay of 3-5 seconds is applied
4. Delay is logged (e.g., "Adding delay of 3.47 seconds...")
5. Request is sent to Ollama
6. Response streams back to the user

## Deployment Notes

- No additional dependencies required (time and random are built-in Python modules)
- No changes needed to Docker, Kubernetes, or other deployment files
- Font loads from Google CDN (no local font files needed)
- Works in all modern browsers
