from pydantic import BaseSettings

class Settings(BaseSettings):
    # Application settings
    APP_NAME: str = "My Fullstack App"
    APP_VERSION: str = "1.0.0"
    
    # Database settings
    DATABASE_URL: str = "sqlite:///./test.db"
    
    # AI settings
    AI_MODEL_PATH: str = "./ai/model"
    
    # Other settings
    DEBUG: bool = True

    class Config:
        env_file = ".env"

settings = Settings()