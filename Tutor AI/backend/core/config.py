from pydantic_settings import BaseSettings,SettingsConfigDict
class Config(BaseSettings):
    mongodb_url:str
    mongodb_dbname:str
    jwt_secretekey:str
    frontend_url:str
    gemini_apikey:str
    gemini_model:str
    input_price_per_million:float
    output_price_per_million:float
    context_window:int
    model_config=SettingsConfigDict(env_file=".env")

settings=Config()
