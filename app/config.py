"""
Application configuration using Pydantic settings
"""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./vendormanagement.db"
    
    # JWT
    SECRET_KEY: str = "mohit1234@"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    # Email SMTP
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_FROM_EMAIL: str = "noreply@vendormanagement.com"
    
    # Reminder Settings
    REMINDER_DAYS: int = 15  # Days before expiry/payment due to send reminders
    
    model_config = {
        "env_file": ".env",
        "case_sensitive": True
    }

settings = Settings()

