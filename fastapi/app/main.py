 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from app.routers import ask, upload, stats, settings
from dotenv import load_dotenv

load_dotenv(
    Path(__file__).resolve().parents[2] / ".env",
    override=True,
)
app = FastAPI(
    title="DocuDocu",
    version="1.0.0",
)

# Angular frontend
origins = [
    "http://localhost:4200",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ask.router)
app.include_router(upload.router)
app.include_router(stats.router)
app.include_router(settings.router)


@app.get("/")
def root():
    return {"message": "FastAPI backend running"}


# uvicorn app.main:app --reload --port 8000