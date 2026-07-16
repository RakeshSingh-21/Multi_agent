from agents.gemma_agent import chat_chart_agent
from agents.llama_agent import llama_agent

def orchestrator(query):

    if "chart" in query.lower():

        chart_type = "bar"
        if "line" in query.lower():
            chart_type = "line"

        return {
            "action": "chart",
            "data": chat_chart_agent(query, chart_type)
        }

    return {
        "action": "text",
        "response": llama_agent(query)
    }
