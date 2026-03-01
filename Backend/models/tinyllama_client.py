"""
models/tinyllama_client.py
Client for querying the TinyLLaMA model via Ollama's local HTTP API.
TinyLLaMA is fast and used for all domain-specific agent analysis.
"""

import requests
import json

OLLAMA_BASE_URL = "http://localhost:11434"
TINYLLAMA_MODEL = "tinyllama"


def query_tinyllama(prompt: str, max_tokens: int = 300) -> str:
    """
    Send a prompt to TinyLLaMA via Ollama and return the response text.
    
    Args:
        prompt: The full prompt string to send.
        max_tokens: Maximum tokens in the response.
    
    Returns:
        Response string from TinyLLaMA, or an error message.
    """
    url = f"{OLLAMA_BASE_URL}/api/generate"
    
    payload = {
        "model": TINYLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,  # Get full response at once
        "options": {
            "num_predict": max_tokens,
            "temperature": 0.3,   # Low temperature = more deterministic/factual
            "top_p": 0.9
        }
    }
    
    try:
        response = requests.post(url, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()
    
    except requests.exceptions.ConnectionError:
        return "ERROR: Cannot connect to Ollama. Make sure Ollama is running (ollama serve)."
    except requests.exceptions.Timeout:
        return "ERROR: TinyLLaMA request timed out."
    except Exception as e:
        return f"ERROR: TinyLLaMA query failed — {str(e)}"
