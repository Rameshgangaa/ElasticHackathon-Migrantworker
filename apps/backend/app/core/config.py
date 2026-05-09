from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    app_name: str = "Worker Rights Agent"
    jwt_secret: str = Field(..., env="JWT_SECRET")
    jwt_algorithm: str = "HS256"
    bedrock_endpoint: str = Field(..., env="BEDROCK_ENDPOINT")
    bedrock_api_key: str = Field(..., env="BEDROCK_API_KEY")
    bedrock_model: str = Field("worker-rights-bedrock-model", env="BEDROCK_MODEL")
    elasticsearch_hosts: str = Field("http://localhost:9200", env="ELASTICSEARCH_HOSTS")
    jina_api_url: str | None = Field(None, env="JINA_API_URL")
    jina_api_key: str | None = Field(None, env="JINA_API_KEY")
    encryption_key: str = Field(..., env="ENCRYPTION_KEY")
    supported_languages: list[str] = ["hi", "kn", "bn", "or", "ta", "te", "en"]
    auth_token_expiry_minutes: int = 60
    audit_index: str = Field("worker_rights_audit", env="AUDIT_INDEX")
    es_index: str = Field("worker_rights_documents", env="ES_INDEX")
    labour_office_contact: str = Field("Bengaluru Labour Office: 080-2297-7044", env="LABOUR_OFFICE_CONTACT")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
