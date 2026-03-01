"""
AgriSathi AI - Main FastAPI Application Entry Point
Initializes the app, registers routes, and sets up the SQLite database on startup.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from memory.database import init_db
from api.chat import router as chat_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database on startup."""
    init_db()
    print("✅ AgriSathi AI backend started. Database initialized.")
    yield
    print("🛑 AgriSathi AI backend shutting down.")

app = FastAPI(
    title="AgriSathi AI",
    description="Multi-Agent Agricultural Intelligence Chatbot Backend",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware - allows frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(chat_router, prefix="/api", tags=["Chat"])

@app.get("/")
def root():
    return {"message": "AgriSathi AI backend is running. Use /api/chat or /api/history."}
