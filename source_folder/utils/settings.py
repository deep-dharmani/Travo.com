from pydantic_settings import SettingsConfigDict,BaseSettings
from pathlib import Path

Base_dir=Path(__file__).resolve().parents[2]

class setting(BaseSettings):
    model_config=SettingsConfigDict(env_file=Base_dir/ ".env", extra="ignore")
    Db_connection:str
    SECRET_KEY:str
    ALGORITHM:str
    MAIL_USERNAME:str
    MAIL_PASSWORD:str
    MAIL_FROM:str
final_setting=setting()