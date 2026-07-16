import re

def math_agent(query):
    if any(op in query for op in "+-*/"):
        try:
            expr = re.sub(r'[^0-9+\-*/(). ]', '', query)
            return f"Result: {eval(expr)}"
        except:
            return None
    return None