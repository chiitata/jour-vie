from django import forms

from jour_vie_base.models import Comment, Video


class VideoUploadForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ["thumbnail", "video_path", "title", "detail_text", "tags"]


class CommentUploadForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
