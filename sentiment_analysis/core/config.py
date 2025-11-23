from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    POSTGRES_URL: str
    MONGO_DATABASE_NAME:str
    MONGODB_URI: str
    MONGO_COLLECTION_NAME: str 

    class Config:
        env_file = ".env"  

settings = Settings()
