from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # Claude API
    claude_api_key: str
    
    # MongoDB
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "job_matcher_db"
    
    # GitHub
    github_token: str
    github_username: str
    
    # WhatsApp
    whatsapp_chat_1_name: str
    whatsapp_chat_2_name: str
    
    # Server
    backend_port: int = 8000
    frontend_port: int = 3000
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()
