from django.shortcuts import render
from django.views import generic

from jour_vie_base.forms import VideoUploadForm

# Create your views here.


class IndexView(generic.TemplateView):
    template_name = "index.html"


class VideoUploadView:
    form = VideoUploadForm()
    render("video_upload.html", {"form": form})
