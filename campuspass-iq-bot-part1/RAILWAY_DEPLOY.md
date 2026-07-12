# نشر CampusPass IQ Bot على Railway

المشروع أصبح جاهزاً للنشر من GitHub على Railway باستخدام `Dockerfile` و`railway.json`.

## مهم جداً

- لم يتم رفع المشروع إلى حسابك على Railway؛ أنت تربط مستودع GitHub بحسابك.
- لا ترفع ملف `.env` إلى GitHub.
- استخدم PostgreSQL في Railway، ولا تعتمد على SQLite في الإنتاج لأن ملفات الحاوية ليست قاعدة بيانات دائمة مناسبة للمشروع.

## الخطوات

1. ارفع محتويات المشروع إلى مستودع GitHub خاص.
2. في Railway أنشئ مشروعاً جديداً واختر **Deploy from GitHub Repo**.
3. اختر مستودع البوت.
4. أضف خدمة PostgreSQL إلى المشروع.
5. في خدمة البوت افتح **Variables** وأضف:

```env
BOT_TOKEN=توكن_البوت
BOT_DISPLAY_NAME=CampusPass IQ Bot
BOT_SHORT_DESCRIPTION=اشتراكات وخدمات طلابية في مكان واحد.
BOT_DESCRIPTION=مرحباً بك في CampusPass IQ Bot — منصة منظمة للاشتراكات والخدمات الطلابية، متابعة الطلبات، العروض، والمساعدة.
SUPPORT_USERNAME=معرف_الدعم_بدون_علامة_@
ADMIN_IDS=معرفك_الرقمي
ENVIRONMENT=production
LOG_LEVEL=INFO
RATE_LIMIT_MESSAGES=8
RATE_LIMIT_WINDOW_SECONDS=5
WELCOME_PHOTO_FILE_ID=
```

6. أضف متغير `DATABASE_URL` كـ Reference Variable من خدمة PostgreSQL إلى خدمة البوت.
7. انشر الخدمة. Railway سيستخدم:
   - `Dockerfile` للبناء.
   - `alembic upgrade head` قبل النشر.
   - `python -m app.main` لتشغيل البوت.
8. راقب **Deploy Logs** حتى تظهر رسالة بدء البوت.

## Redis

Redis غير مطلوب في Part 1. عند إضافة جلسات تسجيل متقدمة أو تشغيل أكثر من نسخة من البوت، أضف Redis واربط `REDIS_URL`.

## ملاحظة رقم الهاتف

لن يستخدم المشروع زر مشاركة جهة الاتصال. في Part 2 سيُطلب من الطالب كتابة رقم الهاتف، ثم يُنظف ويُفحص برمجياً بصيغة عراقية. الأساس الحالي يحتوي بالفعل على المدقق في:

```text
app/utils/phone.py
```
