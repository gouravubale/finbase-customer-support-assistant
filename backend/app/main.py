import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.chat import router as chat_router


app = FastAPI(
    title="FinBase Customer Support Assistant",
    description="AI-powered FinTech customer support using RAG",
    version="1.0.0"
)



allowed_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

frontend_url = os.getenv("FRONTEND_URL", "").strip()

if frontend_url:
    allowed_origins.append(frontend_url.rstrip("/"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)



app.include_router(chat_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to FinBase Customer Support Assistant",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
