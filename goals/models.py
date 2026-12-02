from django.conf import settings
from django.db import models


class Goal(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=160)
    created_at = models.DateTimeField(auto_now_add=True)
