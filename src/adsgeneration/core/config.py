from pydantic_settings import BaseSettings, SettingsConfigDict
from typing_extensions import Literal


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="config/.env",
        env_ignore_empty=True,
        extra="ignore",
    )

    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str

    ENVIRONMENT: Literal["local", "staging", "production"] = "local"

    # LLM settings
    LLM_URL: str
    LLM_API_KEY: str
    DEFAULT_MODEL: str

    # API DEPLOY HOST
    APP_HOST: str
    APP_PORT: int


settings = Settings()
