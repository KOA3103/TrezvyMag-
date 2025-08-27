from django.db import models


class Achievement(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    level_required = models.IntegerField(default=1)
    token_reward = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
