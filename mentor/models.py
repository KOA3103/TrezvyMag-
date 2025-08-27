from django.db import models


class MentorMessage(models.Model):
    user = models.ForeignKey("users.UserProfile", on_delete=models.CASCADE)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
