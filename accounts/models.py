from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.


class CustomUser(AbstractUser):
    icon = models.ImageField()
    intro = models.TextField()

    def __str__(self):
        return self.username
