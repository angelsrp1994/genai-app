from typing import Literal

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    llm_mode: Literal["local", "remote"] = "local"
    llm_endpoint: str = "http://localhost:8000/v1"
    llm_api_key: str = "EMPTY"
    max_tokens: int = 2000


settings = Settings()
