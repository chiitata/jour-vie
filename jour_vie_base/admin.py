# Register your models here.
from django.contrib import admin

from accounts.models import CustomUser

# from .models import CustomUser,Message
from jour_vie_base.models import Comment, Follow, Like, Tag, Video

# 正しいインポート
# Register your models here.

admin.site.register(Video)
admin.site.register(Tag)
admin.site.register(CustomUser)
admin.site.register(Comment)
admin.site.register(Like)
admin.site.register(Follow)
