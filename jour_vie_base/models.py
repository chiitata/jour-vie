from django.db import models
from django.utils import timezone

from accounts.models import CustomUser

# Create your models here.


class Tag(models.Model):
    tag_name = models.CharField(max_length=255)

    def __str__(self):
        return self.tag_name


class Video(models.Model):
    video_path = models.FileField()
    title = models.CharField(max_length=255)
    thumbnail = models.ImageField()
    view_count = models.IntegerField(default=0)
    uploaded_date = models.DateTimeField(default=timezone.now)
    detail_text = models.TextField()
    uploaded_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag)

    def __str__(self):
        return self.title

    # place_infoは保留


class Follow(models.Model):
    following = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="following")
    followed = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="followed")

    def __str__(self):
        return self.following.username


class Like(models.Model):
    people_who_like = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name="people_who_like"
    )
    favorite_video = models.ForeignKey(
        Video, on_delete=models.CASCADE, related_name="favorite_video"
    )

    def __str__(self):
        return self.people_who_like.username


class Comment(models.Model):
    commented_by = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name="commented_by"
    )
    commented_on = models.ForeignKey(Video, on_delete=models.CASCADE, related_name="commented_on")
    content = models.TextField()
    commented_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.commented_on.title
