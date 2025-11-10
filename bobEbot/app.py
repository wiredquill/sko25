#!/usr/bin/env python3
"""
Bob-E - AI SRE Assistant for Ollama
Enhanced version with separate system prompt and knowledge base support
"""

import os
import sys
import json
import time
import random
import argparse
import requests
from datetime import datetime
from flask import Flask, render_template, request, jsonify, Response
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OllamaClient:
    def __init__(self, base_url="http://localhost:11434", model="llama3.2"):
        self.base_url = base_url.rstrip('/')
        self.model = model
        self.system_prompt = ""
        self.knowledge_base = ""
        self.conversation_history = []
        
    def load_system_prompt(self, system_prompt_file):
        """Load Bob-E's persona and system prompt from file"""
        if system_prompt_file and os.path.exists(system_prompt_file):
            try:
                with open(system_prompt_file, 'r', encoding='utf-8') as f:
                    self.system_prompt = f.read().strip()
                logger.info(f"Loaded system prompt from {system_prompt_file} ({len(self.system_prompt)} characters)")
                return True
            except Exception as e:
                logger.error(f"Error loading system prompt file: {e}")
                return False
        return False
    
    def load_knowledge_base(self, knowledge_file):
        """Load knowledge base facts from file"""
        if knowledge_file and os.path.exists(knowledge_file):
            try:
                with open(knowledge_file, 'r', encoding='utf-8') as f:
                    self.knowledge_base = f.read().strip()
                logger.info(f"Loaded knowledge base from {knowledge_file} ({len(self.knowledge_base)} characters)")
                return True
            except Exception as e:
                logger.error(f"Error loading knowledge base file: {e}")
                return False
        return False
    
    def load_context_from_file(self, context_file_path):
        """Legacy support - load context as knowledge base"""
        return self.load_knowledge_base(context_file_path)
    
    def build_system_prompt(self):
        """Build comprehensive system prompt with persona + knowledge"""
        # Start with Bob-E's persona if loaded, otherwise use default
        if self.system_prompt:
            full_prompt = self.system_prompt
        else:
            full_prompt = """You are Bob-E, an expert Site Reliability Engineer and Kubernetes specialist. 
You help with infrastructure automation, system troubleshooting, and DevOps best practices. 
You're friendly but technical, love automation, and always suggest the most reliable solutions."""
        
        # Add knowledge base if available
        if self.knowledge_base:
            full_prompt += f"""

You have access to the following technical knowledge base. Use this information when relevant:

{self.knowledge_base}

When answering questions, reference your knowledge base when applicable, but also use your expertise as an SRE to provide comprehensive solutions."""
        
        return full_prompt
    
    def chat_stream(self, user_message, include_history=True):
        """Send message to Ollama and get streaming response"""
        try:
            # Add random delay of 3-5 seconds before processing
            delay = random.uniform(3.0, 5.0)
            logger.info(f"Adding delay of {delay:.2f} seconds before processing response")
            time.sleep(delay)
            
            # Build messages array
            messages = []
            
            # Add system message with Bob-E's persona and knowledge
            system_prompt = self.build_system_prompt()
            messages.append({"role": "system", "content": system_prompt})
            
            # Add conversation history if requested
            if include_history:
                messages.extend(self.conversation_history)
            
            # Add current user message
            messages.append({"role": "user", "content": user_message})
            
            # Prepare request
            url = f"{self.base_url}/api/chat"
            payload = {
                "model": self.model,
                "messages": messages,
                "stream": True
            }
            
            response = requests.post(url, json=payload, stream=True)
            response.raise_for_status()
            
            # Collect full response
            full_response = ""
            for line in response.iter_lines():
                if line:
                    try:
                        data = json.loads(line.decode('utf-8'))
                        if 'message' in data and 'content' in data['message']:
                            content = data['message']['content']
                            full_response += content
                            yield content
                        if data.get('done', False):
                            break
                    except json.JSONDecodeError:
                        continue
            
            # Add to conversation history
            self.conversation_history.append({"role": "user", "content": user_message})
            self.conversation_history.append({"role": "assistant", "content": full_response})
            
            # Keep history manageable (last 10 exchanges)
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Error communicating with Ollama: {e}")
            yield f"Error: Could not connect to Ollama at {self.base_url}"
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            yield f"Error: {str(e)}"
    
    def chat_single(self, user_message, include_history=True):
        """Get complete response (non-streaming)"""
        response_parts = list(self.chat_stream(user_message, include_history))
        return "".join(response_parts)
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        logger.info("Conversation history cleared")
    
    def get_models(self):
        """Get available models from Ollama"""
        try:
            url = f"{self.base_url}/api/tags"
            response = requests.get(url)
            response.raise_for_status()
            return response.json().get('models', [])
        except Exception as e:
            logger.error(f"Error fetching models: {e}")
            return []

def cli_interface():
    """Command line interface for Bob-E"""
    parser = argparse.ArgumentParser(description='Bob-E - AI SRE Assistant for Ollama')
    parser.add_argument('--url', default=os.getenv('OLLAMA_URL', 'http://localhost:11434'),
                       help='Ollama base URL (default: http://localhost:11434)')
    parser.add_argument('--model', default=os.getenv('OLLAMA_MODEL', 'llama3.2'),
                       help='Model name (default: llama3.2)')
    parser.add_argument('--system-prompt', default=os.getenv('SYSTEM_PROMPT_FILE'),
                       help='Path to system prompt file (Bob-E\'s persona)')
    parser.add_argument('--knowledge-base', default=os.getenv('KNOWLEDGE_BASE_FILE'),
                       help='Path to knowledge base file')
    parser.add_argument('--context-file', default=os.getenv('CONTEXT_FILE'),
                       help='Path to context file (legacy - uses as knowledge base)')
    parser.add_argument('--single', action='store_true',
                       help='Single question mode (no conversation history)')
    
    args = parser.parse_args()
    
    # Initialize Bob-E
    client = OllamaClient(args.url, args.model)
    
    # Load system prompt (Bob-E's persona)
    if args.system_prompt:
        if client.load_system_prompt(args.system_prompt):
            print(f"✓ Loaded Bob-E's persona from {args.system_prompt}")
        else:
            print(f"✗ Failed to load system prompt from {args.system_prompt}")
    
    # Load knowledge base
    knowledge_loaded = False
    if args.knowledge_base:
        if client.load_knowledge_base(args.knowledge_base):
            print(f"✓ Loaded knowledge base from {args.knowledge_base}")
            knowledge_loaded = True
    elif args.context_file:
        if client.load_knowledge_base(args.context_file):
            print(f"✓ Loaded knowledge base from {args.context_file}")
            knowledge_loaded = True
    
    if not knowledge_loaded:
        print("ℹ Running without external knowledge base")
    
    print(f"🤖 Bob-E SRE Assistant - Connected to {args.url} using model '{args.model}'")
    print("Commands: 'quit'/'exit' to leave, 'clear' for new conversation, 'models' to list models")
    print("=" * 60)
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Bob-E: Stay reliable out there! 👋")
                break
            elif user_input.lower() == 'clear':
                client.clear_history()
                print("✓ Conversation history cleared")
                continue
            elif user_input.lower() == 'models':
                models = client.get_models()
                if models:
                    print("Available models:")
                    for model in models:
                        print(f"  - {model['name']}")
                else:
                    print("No models found or error fetching models")
                continue
            elif not user_input:
                continue
            
            print("\n🤖 Bob-E: ", end="", flush=True)
            
            # Stream response
            for chunk in client.chat_stream(user_input, include_history=not args.single):
                print(chunk, end="", flush=True)
            print()  # New line after response
            
        except KeyboardInterrupt:
            print("\nBob-E: Until next time! 👋")
            break
        except Exception as e:
            print(f"\nError: {e}")

# Flask Web Interface
app = Flask(__name__)

# Global client instance
web_client = None

def init_web_client():
    """Initialize Bob-E web client with environment variables"""
    global web_client
    ollama_url = os.getenv('OLLAMA_URL', 'http://localhost:11434')
    model = os.getenv('OLLAMA_MODEL', 'llama3.2')
    system_prompt_file = os.getenv('SYSTEM_PROMPT_FILE')
    knowledge_base_file = os.getenv('KNOWLEDGE_BASE_FILE')
    context_file = os.getenv('CONTEXT_FILE')  # Legacy support
    
    web_client = OllamaClient(ollama_url, model)
    
    # Load system prompt (Bob-E's persona)
    if system_prompt_file:
        web_client.load_system_prompt(system_prompt_file)
        logger.info(f"Web interface loaded Bob-E's persona from {system_prompt_file}")
    
    # Load knowledge base
    if knowledge_base_file:
        web_client.load_knowledge_base(knowledge_base_file)
        logger.info(f"Web interface loaded knowledge base from {knowledge_base_file}")
    elif context_file:
        web_client.load_knowledge_base(context_file)
        logger.info(f"Web interface loaded knowledge base from {context_file}")

@app.route('/')
def index():
    """Bob-E's main interface"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def api_chat():
    """API endpoint for chatting with Bob-E"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Message is required'}), 400
        
        def generate():
            try:
                for chunk in web_client.chat_stream(user_message):
                    yield f"data: {json.dumps({'content': chunk})}\n\n"
                yield f"data: {json.dumps({'done': True})}\n\n"
            except Exception as e:
                yield f"data: {json.dumps({'error': str(e)})}\n\n"
        
        return Response(generate(), mimetype='text/plain')
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clear', methods=['POST'])
def api_clear():
    """Clear Bob-E's conversation history"""
    web_client.clear_history()
    return jsonify({'status': 'cleared'})

@app.route('/api/status', methods=['GET'])
def api_status():
    """Get Bob-E's system status"""
    return jsonify({
        'status': 'online',
        'bot_name': 'Bob-E',
        'description': 'AI SRE Assistant',
        'ollama_url': web_client.base_url,
        'model': web_client.model,
        'has_system_prompt': bool(web_client.system_prompt),
        'has_knowledge_base': bool(web_client.knowledge_base),
        'system_prompt_length': len(web_client.system_prompt) if web_client.system_prompt else 0,
        'knowledge_base_length': len(web_client.knowledge_base) if web_client.knowledge_base else 0,
        'history_length': len(web_client.conversation_history)
    })

@app.route('/api/models', methods=['GET'])
def api_models():
    """Get available models"""
    models = web_client.get_models()
    return jsonify({'models': models})

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'web':
        # Web interface mode
        init_web_client()
        port = int(os.getenv('PORT', 5002))
        host = os.getenv('HOST', '0.0.0.0')
        app.run(host=host, port=port, debug=False)
    else:
        # CLI mode
        cli_interface()
