from fastapi import FastAPI
from backend.websocket import router

app = FastAPI(title="Clinical Voice AI Agent")

app.include_router(router)

@app.get("/")
def health_check():
    return {"status": "running"}