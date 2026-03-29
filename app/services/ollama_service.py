import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"


def run_ollama(prompt, images):

    payload = {
        "model": "qwen3-vl:4b",
        "prompt": prompt,
        "images": images,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    result = response.json()["response"]

    try:
        return json.loads(result)
    except:
        return {"error": result}