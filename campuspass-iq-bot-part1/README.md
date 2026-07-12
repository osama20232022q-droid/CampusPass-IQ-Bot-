# CampusPass IQ Bot — Part 1

الهيكل الأساسي الآمن والقابل للتوسعة لبوت **CampusPass IQ Bot**.

## ما يعمل في هذا الجزء؟

- `/start` ينشئ أو يحدث سجل المستخدم في قاعدة البيانات.
- الأوامر الجانبية محصورة في: `/start` و`/help` و`/support`.
- بقية وظائف البوت موجودة في لوحة كيبورد رئيسية منظمة.
- زر لوحة الإدارة يظهر فقط للمعرفات الموجودة في `ADMIN_IDS`.
- إعداد وصف البوت والـAbout والأوامر تلقائياً عند التشغيل.
- دعم SQLite محلياً وPostgreSQL للإنتاج.
- حماية أولية من الإغراق Rate Limiting.
- جلسة قاعدة بيانات مستقلة لكل تحديث.
- سجل أخطاء منظم دون طباعة التوكن.
- Docker وGitHub Actions وDependabot واختبارات أولية.
- إعداد Railway جاهز بواسطة `railway.json` ودليل نشر مستقل.
- تم اعتماد إدخال رقم الهاتف كتابياً في الجزء القادم، دون طلب مشاركة جهة الاتصال.

> هذا الجزء هو الأساس فقط. التسجيل التفصيلي، المنصات، العروض، الدفع، الإيميلات، الأكواد، التقارير وGemini ستضاف كأجزاء مستقلة فوق هذا الهيكل.

## 1) إنشاء البوت من BotFather

راجع الملف: [`BOTFATHER_SETUP.md`](BOTFATHER_SETUP.md)

## 2) التشغيل المحلي للمبتدئ

### المتطلبات

- Python 3.12 أو أحدث.
- حساب Telegram وبوت منشأ من `@BotFather`.

### الخطوات

```bash
# 1. انسخ المشروع وافتح مجلده
git clone YOUR_REPOSITORY_URL
cd campuspass-iq-bot

# 2. أنشئ بيئة افتراضية
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

# 3. ثبّت المتطلبات
pip install -r requirements-dev.txt

# 4. أنشئ ملف الأسرار
cp .env.example .env
```

على Windows يمكن نسخ `.env.example` وتسميته `.env` يدوياً.

افتح `.env` وعدّل:

```env
BOT_TOKEN=التوكن_من_BotFather
SUPPORT_USERNAME=معرف_الدعم_بدون_علامة_@ 
ADMIN_IDS=معرفك_الرقمي_في_تيليغرام
```

ثم:

```bash
alembic upgrade head
python -m app.main
```

## 3) معرفة Telegram ID الخاص بك

استخدم بوت موثوق لمعرفة المعرف الرقمي مؤقتاً، أو أضف Logging في نسخة اختبار فقط. لا تستخدم اسم المستخدم `@username` كصلاحية مالك؛ الصلاحية تعتمد على الرقم `Telegram ID`.

لأكثر من أدمن:

```env
ADMIN_IDS=123456789,987654321
```

## 4) النشر على Railway

راجع الملف: [`RAILWAY_DEPLOY.md`](RAILWAY_DEPLOY.md)

المشروع لا يُرفع تلقائياً إلى حسابك؛ اربط مستودع GitHub بخدمة Railway وأضف متغيرات البيئة وقاعدة PostgreSQL.

## 5) التشغيل بواسطة Docker

عدّل كلمة مرور PostgreSQL في `docker-compose.yml` قبل الاستخدام الحقيقي، ثم:

```bash
cp .env.example .env
docker compose up -d --build
```

مشاهدة السجلات:

```bash
docker compose logs -f bot
```

## 6) رفع المشروع إلى GitHub

```bash
git init
git add .
git commit -m "Initial secure bot foundation"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

**مهم:** تأكد أن `.env` غير ظاهر في الملفات المرفوعة. المستودع يجب أن يحتوي `.env.example` فقط.

## 7) الاختبارات والفحص

```bash
ruff check .
pytest -q
```

GitHub Actions يشغلهما تلقائياً عند كل Push أو Pull Request.

## 8) أين أغيّر النصوص والأزرار؟

- النصوص: `app/core/constants.py`
- لوحة الكيبورد: `app/keyboards/reply.py`
- أوامر البداية والمساعدة: `app/handlers/`
- إعدادات البوت: `.env`
- المستخدمون: `app/db/models/user.py`

لاحقاً ننقل النصوص والأزرار التي تريد إدارتها من لوحة الأدمن إلى قاعدة البيانات، بدل تعديل الكود يدوياً.

## 9) الأمان

راجع [`SECURITY.md`](SECURITY.md). لا ترفع التوكن أو كلمات المرور أو مفاتيح Gemini أو الدفع إلى GitHub.
