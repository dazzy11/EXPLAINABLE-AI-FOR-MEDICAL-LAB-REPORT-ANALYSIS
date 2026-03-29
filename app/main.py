from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from .routes import router

app = FastAPI(title="Medical AI Analyzer")

app.include_router(router)

@app.get("/", response_class=HTMLResponse)
def home():

    with open("app/templates/index.html") as f:
        return f.read()