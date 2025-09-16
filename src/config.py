
import os

from pydantic_settings import BaseSettings

env = os.getenv("ENVIRONMENT", "dev").lower()

class BaseConfig(BaseSettings): 
    DATABASE_URL:str
    SECRET_KEY:str
    DEBUG:bool = True
    class Config:
        env_file = f".env.{env}"  # loads .env.dev, .env.prod, or .env.test
        env_file_encoding = "utf-8"
        extra = "ignore"
    
class DevelopmentConfig(BaseConfig):
    pass

class TestingConfig(BaseConfig):
    pass
    
class ProductionConfig(BaseConfig):
    DEBUG:bool = False
    
if env == "dev":
    settings = DevelopmentConfig()
elif env == "test":
    settings = TestingConfig()
else:
    settings = ProductionConfig()
    

    
    
    
    