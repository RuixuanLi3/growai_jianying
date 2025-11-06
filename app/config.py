
from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    PROJECTS_DIR: str = os.getenv("PROJECTS_DIR", "./projects")
    ASSETS_DIR: str = os.getenv("ASSETS_DIR", "/workspace/assets")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    DEFAULT_FPS: int = int(os.getenv("DEFAULT_FPS", "30"))

settings = Settings()
