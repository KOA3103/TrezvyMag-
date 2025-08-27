from django.db import models


class TelegramUser(models.Model):
    telegram_id = models.BigIntegerField(unique=True)
    username = models.CharField(max_length=255, blank=True, null=True)
    first_name = models.CharField(max_length=255, blank=True, null=True)
    last_name = models.CharField(max_length=255, blank=True, null=True)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username or self.telegram_id}"


class BotSession(models.Model):
    user = models.ForeignKey(TelegramUser, on_delete=models.CASCADE)
    state = models.CharField(max_length=255)
    context = models.JSONField(default=dict)
    updated_at = models.DateTimeField(auto_now=True)


class BotCommandLog(models.Model):
    user = models.ForeignKey(TelegramUser, on_delete=models.CASCADE)
    command = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)
