"""
models/phi_client.py
Client for querying the Phi model via Ollama's local HTTP API.
Phi is used ONLY by FarmerAdvisorAgent for final decision-making and explanation.
Phi has stronger reasoning than TinyLLaMA but is slower.
"""

import requests

OLLAMA_BASE_URL = "http://localhost:11434"
PHI_MODEL = "phi"


def query_phi(prompt: str, max_tokens: int = 600) -> str:
    """
    Send a prompt to the Phi model via Ollama and return the response text.
    
    Args:
        prompt: The full combined prompt with all agent insights.
        max_tokens: Maximum tokens in response (higher than TinyLLaMA for detailed advice).
    
    Returns:
        Response string from Phi, or an error message.
    """
    url = f"{OLLAMA_BASE_URL}/api/generate"
    
    payload = {
        "model": PHI_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": max_tokens,
            "temperature": 0.4,   # Slightly higher temp for more natural language
            "top_p": 0.9
        }
    }
    
    try:
        response = requests.post(url, json=payload, timeout=120)  # Phi is slower
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()
    
    except requests.exceptions.ConnectionError:
        return "ERROR: Cannot connect to Ollama. Make sure Ollama is running (ollama serve)."
    except requests.exceptions.Timeout:
        return "ERROR: Phi model request timed out. The model may need more time."
    except Exception as e:
        return f"ERROR: Phi query failed — {str(e)}"
