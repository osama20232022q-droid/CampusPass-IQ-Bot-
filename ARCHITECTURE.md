# Architecture — Part 1

```text
Telegram User
    │
    ▼
aiogram Dispatcher
    │
    ├── Rate-limit middleware
    ├── Database-session middleware
    │
    ├── /start handler
    ├── /help handler
    ├── /support handler
    ├── Main keyboard handlers
    └── Admin access stub
            │
            ▼
      Service layer
            │
            ▼
   SQLAlchemy async ORM
            │
      SQLite / PostgreSQL
```

## مبادئ الهيكل

- الـHandlers لا تحتوي منطقاً مالياً أو قواعد بيانات معقدة.
- منطق الأعمال يوضع داخل `services`.
- البيانات داخل `db/models`.
- النصوص المركزية داخل `core/constants.py`.
- كل ميزة كبيرة ستضاف كRouter وService وModels مستقلة.
- لوحة الأدمن مستقبلاً ستغيّر إعدادات وقيم قاعدة البيانات، لا ملفات Python مباشرة.
