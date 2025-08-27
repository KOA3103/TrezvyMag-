from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    # 🌟 TrezvyMag modules
    path("users/", include("users.urls")),
    path("quests/", include("quests.urls")),
    path("rewards/", include("rewards.urls")),
    path("mentor/", include("mentor.urls")),
    path("gamification/", include("gamification.urls")),
    path("bot/", include("telegram_bot.urls")),
]
