from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
  database_url: str = 'postgresql+psycopg://gnomades:gnomades@db:5432/gnomades'
  ollama_base_url: str = 'http://llm:11434'


@lru_cache
def get_settings() -> Settings:
  return Settings()
