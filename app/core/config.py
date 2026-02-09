from pydantic_settings import BaseSettings
from typing import Literal

class Settings(BaseSettings):
    PROJECT_NAME: str = "Nexus CRM"
    ENVIRONMENT: Literal["local", "dev", "stage", "prod"] = "local"
    DATABASE_URL: str 
    SECRET_KEY: str

    class Config:
        env_file = ".env"

settings = Settings()