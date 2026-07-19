from __future__ import annotations

from functools import lru_cache
from typing import Any

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    bot_token: str = Field(alias="BOT_TOKEN")
    admin_ids: frozenset[int] = Field(alias="ADMIN_IDS")
    support_username: str = Field(default="", alias="SUPPORT_USERNAME")
    database_url: str = Field(
        default="sqlite+aiosqlite:///./bot.db", alias="DATABASE_URL"
    )

    bot_name: str = Field(default="CampusPass IQ Bot", alias="BOT_NAME")
    bot_short_description: str = Field(
        default="Student subscriptions and digital services",
        alias="BOT_SHORT_DESCRIPTION",
    )
    bot_description: str = Field(
        default="بوت اشتراكات وخدمات طلابية.", alias="BOT_DESCRIPTION"
    )
    welcome_photo: str = Field(default="", alias="WELCOME_PHOTO")

    welcome_text: str = Field(
        default="مرحباً بك في CampusPass IQ Bot", alias="WELCOME_TEXT"
    )
    help_text: str = Field(
        default="اختر القسم المطلوب من القائمة الرئيسية.", alias="HELP_TEXT"
    )
    support_text: str = Field(
        default="اكتب مشكلتك بالتفصيل.", alias="SUPPORT_TEXT"
    )
    privacy_text: str = Field(
        default="نستخدم بياناتك لتقديم الخدمة فقط.", alias="PRIVACY_TEXT"
    )
    terms_text: str = Field(
        default="استخدم معلومات صحيحة والتزم بالشروط.", alias="TERMS_TEXT"
    )
    no_offers_text: str = Field(
        default="لا توجد عروض متاحة حالياً.", alias="NO_OFFERS_TEXT"
    )

    btn_services: str = Field(default="🛍 الاشتراكات والخدمات", alias="BTN_SERVICES")
    btn_profile: str = Field(default="👤 معلوماتي", alias="BTN_PROFILE")
    btn_offers: str = Field(default="🔥 العروض", alias="BTN_OFFERS")
    btn_orders: str = Field(default="📦 طلباتي", alias="BTN_ORDERS")
    btn_points: str = Field(default="🎁 نقاطي ودعواتي", alias="BTN_POINTS")
    btn_help: str = Field(default="💬 المساعدة", alias="BTN_HELP")
    btn_admin: str = Field(default="🛡 لوحة الإدارة", alias="BTN_ADMIN")

    environment: str = Field(default="development", alias="ENVIRONMENT")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    timezone: str = Field(default="Asia/Baghdad", alias="TIMEZONE")
    require_postgres_in_production: bool = Field(
        default=True, alias="REQUIRE_POSTGRES_IN_PRODUCTION"
    )
    registration_required: bool = Field(default=True, alias="REGISTRATION_REQUIRED")
    enable_ai: bool = Field(default=False, alias="ENABLE_AI")
    gemini_api_key: str = Field(default="", alias="GEMINI_API_KEY")

    @field_validator("admin_ids", mode="before")
    @classmethod
    def parse_admin_ids(cls, value: Any) -> frozenset[int]:
        if isinstance(value, (set, frozenset, list, tuple)):
            return frozenset(int(item) for item in value)
        if isinstance(value, int):
            return frozenset({value})
        if not isinstance(value, str) or not value.strip():
            raise ValueError("ADMIN_IDS is required")
        cleaned = value.replace(";", ",").replace(" ", ",")
        ids = {int(item) for item in cleaned.split(",") if item.strip()}
        if not ids:
            raise ValueError("ADMIN_IDS must contain at least one Telegram ID")
        return frozenset(ids)

    @field_validator("support_username")
    @classmethod
    def clean_username(cls, value: str) -> str:
        return value.strip().lstrip("@")

    @field_validator("database_url")
    @classmethod
    def normalize_database_url(cls, value: str) -> str:
        value = value.strip()
        if value.startswith("postgres://"):
            return value.replace("postgres://", "postgresql+asyncpg://", 1)
        if value.startswith("postgresql://"):
            return value.replace("postgresql://", "postgresql+asyncpg://", 1)
        return value

    @field_validator(
        "welcome_text",
        "help_text",
        "support_text",
        "privacy_text",
        "terms_text",
        "no_offers_text",
        "bot_description",
    )
    @classmethod
    def expand_newlines(cls, value: str) -> str:
        return value.replace("\\n", "\n").strip()

    @model_validator(mode="after")
    def validate_runtime(self) -> "Settings":
        if ":" not in self.bot_token or len(self.bot_token) < 20:
            raise ValueError("BOT_TOKEN appears invalid")
        production = self.environment.lower() == "production"
        is_sqlite = self.database_url.startswith("sqlite")
        if production and self.require_postgres_in_production and is_sqlite:
            raise ValueError(
                "Production requires PostgreSQL. Add DATABASE_URL=${{Postgres.DATABASE_URL}}"
            )
        if self.enable_ai and not self.gemini_api_key:
            raise ValueError("ENABLE_AI=true requires GEMINI_API_KEY")
        return self

    def is_admin(self, telegram_id: int) -> bool:
        return telegram_id in self.admin_ids


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
