"""Security settings for the hardened FastAPI starter."""

from __future__ import annotations

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class SecuritySettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="API_SECURITY_", env_file=".env", extra="ignore")

    service_name: str = "api"
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])
    cors_allow_credentials: bool = False
    max_body_bytes: int = Field(default=1_000_000, gt=0)
    content_security_policy: str = (
        "default-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'"
    )
    hsts_max_age: int = Field(default=31536000, ge=0)
    enable_docs: bool = False

    @field_validator("cors_origins", mode="before")
    @classmethod
    def _split_origins(cls, value):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    @model_validator(mode="after")
    def _validate_cors(self):
        if self.cors_allow_credentials and "*" in self.cors_origins:
            raise ValueError("wildcard CORS origin cannot be combined with credentials")
        for origin in self.cors_origins:
            if origin != "*" and not origin.startswith(("http://", "https://")):
                raise ValueError(f"CORS origin must be http(s): {origin}")
        return self
