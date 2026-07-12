# ابدأ من هنا

## الملفات الثلاثة التي ستعدلها الآن فقط

### 1. `.env`

انسخ `.env.example` وسمّه `.env`، ثم ضع:

```env
BOT_TOKEN=توكن_البوت
SUPPORT_USERNAME=معرف_الدعم_بدون_@
ADMIN_IDS=معرفك_الرقمي
```

لا ترفع `.env` إلى GitHub.

### 2. `BOTFATHER_SETUP.md`

اتبع التعليمات لإضافة:

- صورة البوت.
- Description.
- About text.
- الأوامر الجانبية الثلاثة.

### 3. `app/core/constants.py`

هذا الملف يحتوي النصوص الظاهرة للمستخدم. لا تعدله الآن إلا إذا أردت تغيير الترحيب.

## تشغيل سريع

```bash
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
# .venv\Scripts\activate       # Windows
pip install -r requirements-dev.txt
alembic upgrade head
python -m app.main
```

## قبل رفع GitHub

```bash
ruff check .
pytest -q
bandit -q -r app
```

ثم ارفع المجلد كله، مع التأكد أن ملف `.env` غير موجود في GitHub.


## Railway

للنشر على Railway اتبع `RAILWAY_DEPLOY.md`. المشروع مجهز، لكنه غير مرفوع إلى حسابك.

## رقم الهاتف

تم إلغاء فكرة زر مشاركة رقم الهاتف. في الجزء الثاني سيكتبه المستخدم نصياً ويُفحص بصيغة عراقية.
