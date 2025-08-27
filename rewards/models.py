from django.db import models


class TokenDrop(models.Model):
    user = models.ForeignKey("users.UserProfile", on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    reason = models.CharField(max_length=255)
    tx_hash = models.CharField(max_length=255, blank=True, null=True)
    dropped_at = models.DateTimeField(auto_now_add=True)
