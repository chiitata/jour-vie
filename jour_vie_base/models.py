from django.db import models
from accounts.models import CustomUser

# Create your models here.

class Video(models.Model):
    title = models.CharField()
    thumbnail = models.ImageField()
    view_count = models.IntegerField()

