from django.contrib import admin
from .models import TelegramUser, BotSession, BotCommandLog

admin.site.register(TelegramUser)
admin.site.register(BotSession)
admin.site.register(BotCommandLog)
