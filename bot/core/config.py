from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    BOT_TOKEN: str
    ADMIN_IDS: List[int]
    UPI_ID: str
    GOOGLE_SHEET_ID: str = ""
    GOOGLE_CREDS_PATH: str = "google_creds.json"
    PORT: int = 8080
    MONGODB_URI: str = ""
    USE_MONGODB: bool = False
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
