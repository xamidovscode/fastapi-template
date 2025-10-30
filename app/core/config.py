from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Async FastAPI"
    debug: bool = False

    database_url: str = "sqlite:///database.db"
    sqlalchemy_echo: bool = True

    jwt_secret: str = ""
    jwt_algorithm: str = "HS256"
    access_token_life_time: int = 3600

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
