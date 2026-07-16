from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from orchestrator import orchestrator
from db import init_db, save_chat

app = FastAPI()

# Static + templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

class Query(BaseModel):
    message: str

# 🔥 Init DB on startup
@app.on_event("startup")
def startup():
    init_db()
    print("✅ DB Ready")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"request":request})


@app.post("/ask")
def ask(q: Query):

    result = orchestrator(q.message)

    # Save only text responses
    if result.get("action") == "text":
        print("Saving to DB....")
        save_chat(q.message, result["response"])

    return result

    
