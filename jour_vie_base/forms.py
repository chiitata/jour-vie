# from bs4 import Tag
from django import forms

from jour_vie_base.models import Comment, Tag, Video


class VideoForm(forms.ModelForm):
    tags = forms.CharField(
        max_length=255,
        required=False,  # タグは任意
        widget=forms.TextInput(attrs={"placeholder": "Enter tags separated by commas"}),
    )

    class Meta:
        model = Video
        fields = ["video_path", "thumbnail", "title", "detail_text", "tags"]


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ["tag_name"]


class CommentUploadForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
