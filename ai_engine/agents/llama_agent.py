import requests

LLAMA_API = "http://127.0.0.1:8080/completion"

def llama_agent(prompt: str):
    res = requests.post(LLAMA_API, json={
        "prompt": prompt,
        "n_predict": 200,
        "temperature": 0.7
    })

    data = res.json()
    return data.get("content", "No response")