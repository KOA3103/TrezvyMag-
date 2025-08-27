from .base import *

DEBUG = False

ALLOWED_HOSTS = ["yourdomain.com", "www.yourdomain.com"]

# 🗄️ PostgreSQL для продакшена
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("POSTGRES_DB", "trezvymag"),
        "USER": os.getenv("POSTGRES_USER", "trezvy"),
        "PASSWORD": os.getenv("POSTGRES_PASSWORD", "securepassword"),
        "HOST": os.getenv("POSTGRES_HOST", "localhost"),
        "PORT": os.getenv("POSTGRES_PORT", "5432"),
    }
}

# 📂 Логирование в отдельный файл
LOGGING["handlers"]["file"]["filename"] = BASE_DIR / "logs" / "log_prod.log"
