from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables (.env file) before proceeding
load_dotenv()

from app.routes.classify import router as classify_router

# Initialize FastAPI application
app = FastAPI(
    title="Document Classification API",
    description="API for classifying logistics documents using OpenAI Vision LLM",
    version="1.0.0"
)

# Optional but recommended CORS configuration for cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register endpoints
app.include_router(classify_router)

@app.get("/")
def health_check():
    """
    A simple health check root endpoint.
    """
    return {"status": "ok", "message": "Document Classification API is running."}
