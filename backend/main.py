from fastapi import FastAPI
from backend.routes import router

app = FastAPI(title="Agentic AI Data Analyst API", version="0.1.0")
app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}
