from .base import *

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# 📦 SQLite для локальной разработки
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# 📂 Логирование в отдельный файл
LOGGING["handlers"]["file"]["filename"] = BASE_DIR / "logs" / "log_dev.log"
