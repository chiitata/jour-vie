# from accounts.models import CustomUser
from django.db.models import Q  # ,Max, OuterRef, Subquery,  Value
from django.shortcuts import render
from django.views import generic

from jour_vie_base.models import Comment, Video

# from django.contrib.auth.decorators import login_required
# from django.db.models.functions import Coalesce

# from accounts.models import CustomUser

# from django.contrib.auth.decorators import login_required
# from django.db.models.functions import Coalesce
# Create your views here.


class IndexView(generic.TemplateView):
    template_name = "index.html"


def home_view(request):
    login_user = request.user

    query = request.GET.get("query")

    videos_found = Video.objects.all().order_by(
        "-uploaded_date"
    )  # 取りあえず全部ビデオ持ってきます。
    if query:
        videos_found = Video.objects.filter(
            Q(uploaded_by__username__icontains=query)
            | Q(title__icontains=query)
            | Q(tags__tag_name__icontains=query)
        ).order_by("-uploaded_date")
    # friends_found= CustomUser.objects.exclude(id=login_user.id)

    videos = []

    for video in videos_found:
        videos.append(
            [
                video,
                video.thumbnail,
                video.video_path,
                video.uploaded_by,
                video.title,
                video.view_count,
                video.uploaded_date,
            ]
        )

    params = {"videos": videos, "user": login_user}

    return render(request, "jour_vie_base/home.html", params)
    # return render(request, "jour_vie_base/home.html")


def video_others_view(request, video_id):
    login_user = request.user
    query = request.GET.get("query")
    if query:
        params = {"query": query}  # どうしたらいいかわからん検索
        # return redirect("")

    video = Video.objects.get(id=video_id)

    # 視聴回数
    # 未視聴なら回数増やす
    if not request.session.get(f"viewed_video_{video_id}", False):
        video.view_count += 1  # 視聴回数を増やす
        video.save()
        # セッションにtrueで視聴済み
        request.session[f"viewed_video_{video_id}"] = True
    comments_get = Comment.objects.filter(commented_on__id=video_id).order_by("-commented_date")
    comments = []
    for comment in comments_get:
        comments.append(
            [
                comment.content,
                comment.commented_by,
                comment.commented_date,
            ]
        )

    params = {"user": login_user, "video": video, "comments": comments}
    return render(request, "jour_vie_base/video_others.html", params)
