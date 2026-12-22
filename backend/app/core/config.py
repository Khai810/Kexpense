"""Cấu hình ứng dụng đọc từ biến môi trường / file .env."""

from typing import Literal

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # Bỏ qua các biến lạ trong .env để tránh crash
    )

    # Môi trường chạy
    ENVIRONMENT: Literal["development", "staging", "production"] = "development"
    DEBUG: bool = True

    # Thông tin ứng dụng
    PROJECT_NAME: str = "Kexpense"
    APP_VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"

    # Bảo mật
    SECRET_KEY: str = Field(default="kexpense-dev-secret-key-at-least-32-characters-long")
    CORS_ORIGINS: list[str] = ["http://localhost:3000"]

    # Database (để sẵn cho Phase 02)
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/kexpense"

    @model_validator(mode="after")
    def validate_production_settings(self) -> "Settings":
        """Fail-fast: chặn khởi động ở production nếu cấu hình không an toàn."""
        if self.ENVIRONMENT == "production":
            if len(self.SECRET_KEY) < 32 or "change-me" in self.SECRET_KEY:
                raise ValueError("Ở production, SECRET_KEY phải dài tối thiểu 32 ký tự!")
            if "localhost" in self.DATABASE_URL:
                raise ValueError("Ở production, DATABASE_URL không được trỏ vào localhost!")
        return self


settings = Settings()
