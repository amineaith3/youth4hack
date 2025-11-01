# backend/config.py
import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me")
    DEBUG = os.getenv("FLASK_ENV", "production") == "development"

    # External API endpoints / keys (set these in .env)
    NASA_API_KEY = os.getenv("NASA_API_KEY", "")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_API_URL = os.getenv("OPENAI_API_URL", "https://api.openai.com/v1/chat/completions")
    GEMINI_API_BASE = os.getenv("GEMINI_API_BASE", "https://aicrafters-image-api.vercel.app")

    # App limits
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50 MB
