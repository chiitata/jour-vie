from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from . import views

app_name = "jour_vie_base"

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("home/", views.home_view, name="home"),
    path("video_others/<int:video_id>/", views.video_others_view, name="video_others"),
    path("upload/", views.upload_video_view, name="video_upload"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
