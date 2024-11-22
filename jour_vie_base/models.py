from django.db import models

# Create your models here.


class Video(models.Model):
    title = models.CharField()
    thumbnail = models.ImageField()
    view_count = models.IntegerField()

    def __str__(self):
        return self.title
