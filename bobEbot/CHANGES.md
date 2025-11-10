# Bobby Chatbot Updates

## Changes Made

### 1. Added SUSE Font from Google Fonts

**File: index.html**

Added the official SUSE font (open-source font from SUSE) using Google Fonts:

- Added font preconnect links in the `<head>` section
- Imported SUSE font with variable weights (100-800)
- Updated the `body` font-family to use 'SUSE' as the primary font
- Falls back to JetBrains Mono, Fira Code, Monaco, Consolas if SUSE is unavailable

The SUSE font is a sans-serif typeface designed by René Bieder, embodying a unique hybrid between geometric and monospaced features. It's the official open-source font from SUSE available at https://fonts.google.com/specimen/SUSE

### 2. Added Random 3-5 Second Delay Before Responses

**File: app.py**

Added a random delay before the chatbot returns responses:

- Imported `time` and `random` modules
- Added delay in the `chat_stream()` method
- Generates a random delay between 3.0 and 5.0 seconds
- Logs the delay duration for debugging purposes
- Delay occurs before the Ollama API call is made

This creates a more realistic response time and gives the appearance of "thinking" before responding.

## Testing

To test the changes:

1. Start the application: `python app.py web`
2. Open your browser to the application URL
3. Send a message - you should notice:
   - The SUSE font being used throughout the interface
   - A 3-5 second delay before Bobby starts responding

## Font Details

The SUSE font provides:
- Modern, clean appearance
- Excellent legibility for digital interfaces
- Multiple weights for flexibility
- Open-source (SIL Open Font License)
- Designed specifically for SUSE's brand identity
