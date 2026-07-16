import requests
import json
import re
from db import get_chat_data  # your DB function


GEMMA_API = "http://127.0.0.1:8007/completion"

# def chat_chart_agent(prompt: str):
#     # 🔥 Step 1: Fetch real data from DB
    # rows = get_chat_data()

#     # Example format:
#     # [{"date": "2026-04-20", "count": 5}, ...]

#     labels = [str(r["id"]) for r in rows]
#     values = [r["response_tokens"] for r in rows]

#     return {
#         "action": "chart",
#         "data": {
#             "type": "line",
#             "labels": labels[::-1],
#             "values": values[::-1]
#         }
#     }

#     # # 🔥 Step 2: Give REAL data to Gemma
#     # prompt = f"""
#     # Convert the following data into JSON chart format.

#     # Data:
#     # Labels: {labels}
#     # Values: {values}

#     # Rules:
#     # - Output ONLY JSON
#     # - No explanation
#     # - Format:
#     # {{
#     #   "type": "bar",
#     #   "labels": [...],
#     #   "values": [...]
#     # }}
#     # """

#     # res = requests.post(GEMMA_API, json={
#     #     "prompt": prompt,
#     #     "temperature": 0.2,
#     #     "n_predict": 200
#     # })

#     # raw = res.json().get("content", "")
#     # print("GEMMA RAW:", raw)

#     # # 🔥 Extract JSON safely
#     # match = re.search(r'\{.*\}', raw, re.DOTALL)
#     # if match:
#     #     return json.loads(match.group())

#     # return {"error": "Invalid chart format"}

    
def chat_chart_agent(prompt, chart_type="bar"):


    rows = get_chat_data()   # this returns list of dicts

    labels = [f"ID {r['id']}" for r in rows]
    values = [r['response_tokens'] for r in rows]

    return {
        "chart_type": chart_type,
        "title": "Chat Token Usage",
        "labels": labels,
        "values": values
    }