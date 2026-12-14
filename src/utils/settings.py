from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    model_config=SettingsConfigDict(env_file='.env',extra='ignore')

    DB_CONNECTION:str
    TOKEN_EXPIRY_TIME:int
    SECRET_KEY:str

settings=Settings()
