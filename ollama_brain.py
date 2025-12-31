import requests

def offline_reply(prompt):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "tinyllama",
        "prompt": prompt,
        "stream": False
    }
    r = requests.post(url, json=payload)
    return r.json()["response"]
