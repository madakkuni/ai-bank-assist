from fastapi import FastAPI

from app.api.chat import router as chat_router

app = FastAPI(title="AI Bank Assist", version="0.1.0", description="AI-powered banking customer service assistant")

app.include_router(chat_router, prefix="/api/v1", tags=["Chat"])

# Provide a simple root endpoint for service identification.
@app.get("/")
def root() -> dict:
    return {"service": "ai-bank-assist", "version": "0.1.0", "status": "running"}

# Provide a simple health endpoint for service availability checks.
@app.get("/health")
def health() -> dict:
    return {"status": "healthy", "service": "ai-bank-assist"}