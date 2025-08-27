from django.db import models

from django.contrib.auth.models import User


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    archetype = models.CharField(
        max_length=50,
        choices=[
            ("coder", "Кодер-Отшельник"),
            ("alchemist", "Алхимик Света"),
            ("warrior", "Воин Воли"),
            ("sage", "Мудрец Web3"),
        ],
    )
    level = models.IntegerField(default=1)
    tokens = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.user.username} ({self.archetype})"
