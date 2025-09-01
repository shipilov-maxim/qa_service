from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str | None = None


settings = Settings()
