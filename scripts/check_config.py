from pydantic import ValidationError

from app.config import get_settings


try:
    settings = get_settings()
except ValidationError as exc:
    print("❌ Variables are incomplete or invalid")
    print(exc)
    raise SystemExit(1) from exc

print("✅ Variables are valid")
print(f"Environment: {settings.environment}")
print(f"Admins: {len(settings.admin_ids)}")
print(f"Database: {'PostgreSQL' if 'postgresql' in settings.database_url else 'SQLite'}")
