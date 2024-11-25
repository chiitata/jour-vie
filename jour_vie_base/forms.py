from django import forms

from jour_vie_base.models import Like, Video


class VideoUploadForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ["thumbnail", "video_path", "title", "detail_text", "tags"]


class LikeRegister(forms.ModelForm):
    class Meta:
        model = Like
        fields = ["people_who_like", "favorite_video"]
