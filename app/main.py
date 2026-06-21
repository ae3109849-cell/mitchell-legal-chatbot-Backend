from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine, Base
from app.routers import auth, content, chat

import app.models.content
import app.models.session

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mitchell Legal Consulting — Chatbot API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(content.router)
app.include_router(chat.router)


@app.get("/api/health", tags=["health"])
def health() -> dict:
    return {"status": "ok"}