from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "mysql+pymysql://focus:focus@localhost:3306/focus_ai"

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
