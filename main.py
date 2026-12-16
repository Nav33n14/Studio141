
from fastapi import FastAPI

app = FastAPI(
    title="Studio141",
    description="Studio141 Entertainment API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "name": "Studio141",
        "status": "Online",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
