from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "postgresql+psycopg://postgres:postgres@db:5432/support_ai"
    llm_model: str = "llama3.2"
    llm_base_url: str = "http://host.docker.internal:11434"
    confidence_threshold: float = 0.60

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
