from pydantic_settings import BaseSettings, SettingsConfigDict
from app.models.weather import WeatherOut

class Settings(BaseSettings):
    database_url: str = "mysql+pymysql://focus:focus@localhost:3306/focus_ai"
    openweather_api_key: str = ""
    openweather_api_url: str = "https://api.openweathermap.org/data/2.5"

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()


