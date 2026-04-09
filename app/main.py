from fastapi import FastAPI
import os

app = FastAPI()

VERSION = "1.0.0"
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

@app.get("/")
def root():
    return {
        "message": "Production ECS App Running",
        "version": VERSION,
        "environment": ENVIRONMENT
    }

@app.get("/health")
def health():
    return {"status": "healthy"}