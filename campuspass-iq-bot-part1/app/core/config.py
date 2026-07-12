from __future__ import annotations

from functools import lru_cache

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env."""

    bot_token: SecretStr = Field(alias="BOT_TOKEN")
    bot_display_name: str = Field(default="CampusPass IQ Bot", alias="BOT_DISPLAY_NAME")
    bot_short_description: str = Field(
        default="اشتراكات وخدمات طلابية في مكان واحد.",
        alias="BOT_SHORT_DESCRIPTION",
    )
    bot_description: str = Field(
        default=(
            "مرحباً بك في CampusPass IQ Bot — منصة منظمة للاشتراكات والخدمات "
            "الطلابية، متابعة الطلبات، العروض، والمساعدة."
        ),
        alias="BOT_DESCRIPTION",
    )
    support_username: str = Field(default="", alias="SUPPORT_USERNAME")
    admin_ids_raw: str = Field(default="", alias="ADMIN_IDS")
    database_url: str = Field(
        default="sqlite+aiosqlite:///./campuspass.db",
        alias="DATABASE_URL",
    )
    redis_url: str | None = Field(default=None, alias="REDIS_URL")
    environment: str = Field(default="development", alias="ENVIRONMENT")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    rate_limit_messages: int = Field(default=8, alias="RATE_LIMIT_MESSAGES", ge=1, le=100)
    rate_limit_window_seconds: int = Field(
        default=5,
        alias="RATE_LIMIT_WINDOW_SECONDS",
        ge=1,
        le=60,
    )
    welcome_photo_file_id: str | None = Field(default=None, alias="WELCOME_PHOTO_FILE_ID")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @field_validator("support_username", mode="before")
    @classmethod
    def normalize_support_username(cls, value: object) -> str:
        return str(value or "").strip().lstrip("@")

    @field_validator("database_url", mode="before")
    @classmethod
    def normalize_database_url(cls, value: object) -> str:
        """Make Railway/Heroku-style PostgreSQL URLs asyncpg-compatible."""
        url = str(value or "").strip()
        if url.startswith("postgres://"):
            return "postgresql+asyncpg://" + url.removeprefix("postgres://")
        if url.startswith("postgresql://"):
            return "postgresql+asyncpg://" + url.removeprefix("postgresql://")
        return url

    @field_validator("redis_url", "welcome_photo_file_id", mode="before")
    @classmethod
    def empty_to_none(cls, value: object) -> object:
        if isinstance(value, str) and not value.strip():
            return None
        return value

    @property
    def admin_ids(self) -> frozenset[int]:
        ids: set[int] = set()
        for item in self.admin_ids_raw.split(","):
            item = item.strip()
            if item:
                try:
                    ids.add(int(item))
                except ValueError as exc:
                    raise ValueError(
                        "ADMIN_IDS must contain comma-separated numeric Telegram IDs"
                    ) from exc
        return frozenset(ids)

    @property
    def is_production(self) -> bool:
        return self.environment.lower() == "production"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
