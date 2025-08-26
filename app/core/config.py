from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Shorty"
    ENV: str = "dev"
    DEBUG: bool = True
    DATABASE_URL: str = "sqlite:///./data.db"

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)


settings = Settings()
