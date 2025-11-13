from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
  api_host: str = '0.0.0.0'
  api_port: int = 8000
  api_debug: bool = True
  database_url: str
  redis_url: str
  minio_endpoint: str
  minio_access_key: str
  minio_secret_key: str
  ia_global_url: str
  ia_household_url: str
  ollama_base_url: str
  jwt_secret: str

  model_config = {
    'env_file': '.env',
    'case_sensitive': False
  }


@lru_cache
def get_settings() -> Settings:
  return Settings()
