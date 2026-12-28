"""FastAPI application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from infrastructure.db.database import SessionLocal
from infrastructure.api.routers.bluesky_oauth import router as bluesky_router
from infrastructure.api.routers.google_oauth import router as google_router
from infrastructure.api.routers.chat import router as chat_router
from infrastructure.api.routers.ws import router as ws_router

app = FastAPI(title="Chat with Simon Jarrett", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(bluesky_router)
app.include_router(google_router)
app.include_router(chat_router)
app.include_router(ws_router)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "service": "chat-with-simon-jarrett"}


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}
