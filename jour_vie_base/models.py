from django.db import models
from django.utils import timezone

# Create your models here.
from accounts.models import CustomUser

# Create your models here.


class Video(models.Model):
    video_path = models.FileField()
    title = models.CharField(max_length=255)
    thumbnail = models.ImageField()
    view_count = models.IntegerField()
    uploaded_date = models.DateTimeField(default=timezone.now)
    detail_text = models.TextField()
    uploaded_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    # tags = models.ManyToManyField(Tag)
    # place_infoは保留

    def __str__(self):
        return self.title
