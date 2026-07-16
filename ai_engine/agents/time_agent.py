from datetime import datetime

def time_agent(query):
    if "time" in query.lower():
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return None