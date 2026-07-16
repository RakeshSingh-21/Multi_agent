import requests

def call_model(prompt, model="llama"):

    if model == "gemma":
        url = "http://127.0.0.1:8007/completion"
    else:
        url = "http://127.0.0.1:8080/completion"

    res = requests.post(url, json={
        "prompt": prompt,
        "n_predict": 200,
        "temperature": 0.7,
        "stop": ["User:", "Assistant:", "<end_of_turn>"]
    })

    return res.json().get("content", "")