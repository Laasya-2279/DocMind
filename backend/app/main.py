from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers (we’ll create these step by step)
from app.api import health
from app.api import upload
from app.api import chat

app = FastAPI(
    title="PrepMate AI",
    description="RAG-based Study & Interview Preparation Assistant",
    version="1.0.0"
)

# CORS (important for frontend later)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # later we’ll restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(health.router, prefix="/api")
app.include_router(upload.router, prefix="/api")
app.include_router(chat.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "PrepMate AI backend running 🚀"}