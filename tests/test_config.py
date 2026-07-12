from app.core.config import Settings


def test_admin_ids_are_parsed_and_deduplicated() -> None:
    settings = Settings(BOT_TOKEN="123:test", ADMIN_IDS="123, 456,123", _env_file=None)
    assert settings.admin_ids == frozenset({123, 456})


def test_support_username_is_normalized() -> None:
    settings = Settings(
        BOT_TOKEN="123:test",
        SUPPORT_USERNAME="@campus_support",
        _env_file=None,
    )
    assert settings.support_username == "campus_support"


def test_railway_postgres_url_is_normalized_for_asyncpg() -> None:
    settings = Settings(
        BOT_TOKEN="123:test",
        DATABASE_URL="postgresql://user:pass@host:5432/db",
        _env_file=None,
    )
    assert settings.database_url == "postgresql+asyncpg://user:pass@host:5432/db"
