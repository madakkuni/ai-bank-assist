from fastapi import FastAPI


app = FastAPI(
    title="AI Bank Assist",
    version="0.1.0",
    description="AI-powered banking customer service assistant",
)


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "ai-bank-assist",
    }