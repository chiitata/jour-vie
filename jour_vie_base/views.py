# from accounts.models import CustomUser
from django.db.models import Q  # ,Max, OuterRef, Subquery,  Value
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views import generic
from django.views.generic.edit import CreateView

from jour_vie_base.forms import VideoUploadForm
from jour_vie_base.models import Comment, Follow, Like, Video

# from django.contrib.auth.decorators import login_required
# from django.db.models.functions import Coalesce

# from accounts.models import CustomUser

# from django.contrib.auth.decorators import login_required
# from django.db.models.functions import Coalesce
# Create your views here.


class IndexView(generic.TemplateView):
    template_name = "index.html"


def home_view(request):  # 全くクエリ最適化など考えていない
    login_user = request.user

    query = request.GET.get("query")
    tag_query = request.GET.get("tag_query")

    videos_found = Video.objects.all().order_by(
        "-uploaded_date"
    )  # 取りあえず全部ビデオ持ってきます。

    if query:
        videos_found = videos_found.filter(
            Q(uploaded_by__username__icontains=query) | Q(title__icontains=query)
        ).order_by("-uploaded_date")
    if tag_query:
        videos_found = videos_found.filter(tags__tag_name__icontains=tag_query).order_by(
            "-uploaded_date"
        )
    order_by_view_count_state = False
    if "order_by_view_count" in request.GET:
        order_by_view_count_state = not order_by_view_count_state
    if order_by_view_count_state:
        videos_found = videos_found.order_by("-view_count")  # ボタンポチポチで変えたかったけど挫折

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

    params = {
        "videos": videos,
        "user": login_user,
        "order_by_view_count_state": order_by_view_count_state,
    }

    return render(request, "jour_vie_base/home.html", params)
    # return render(request, "jour_vie_base/home.html")


def video_others_view(request, video_id):  # 全くクエリ最適化など考えていない
    login_user = request.user
    video = Video.objects.get(id=video_id)

    # 視聴回数
    # 未視聴なら回数増やす
    if not request.session.get(f"viewed_video_{video_id}", False):
        video.view_count += 1  # 視聴回数を増やす
        video.save()
        # セッションにtrueで視聴済み
        request.session[f"viewed_video_{video_id}"] = True

    # いいね機能
    like = Like.objects.filter(people_who_like=request.user, favorite_video=video)
    if request.method == "POST" and request.POST.get("like") == "like":
        new_like = Like(people_who_like=request.user, favorite_video=video)
        new_like.save()  # いいね

    if request.method == "POST" and request.POST.get("like_cancel") == "like_cancel":
        like.delete()  # いいね解除

    like_state = False  # もともとfalseを設定しといて、すでにいいねしてたらtrueに変更する感じ
    if like.exists():
        like_state = True

    # フォロー機能
    follow = Follow.objects.filter(following=request.user, followed=video.uploaded_by)
    if request.method == "POST" and request.POST.get("follow") == "follow":
        new_follow = Follow(following=request.user, followed=video.uploaded_by)
        new_follow.save()  # フォローする

    if request.method == "POST" and request.POST.get("follow_cancel") == "follow_cancel":
        follow.delete()  # フォロー解除

    follow_state = False  # もともとfalseを設定しといてすでにfollowしてたらtrueに変更する感じ
    if follow.exists():
        follow_state = True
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

    params = {
        "user": login_user,
        "video": video,
        "comments": comments,
        "like_state": like_state,
        "follow_state": follow_state,
    }
    return render(request, "jour_vie_base/video_others.html", params)


class VideoUploadView(CreateView):
    template_name = "video_upload.html"
    form_class = VideoUploadForm
    success_url = reverse_lazy("home")  # アップロード後にリダイレクトするURL


def upload_video_view(request):
    if request.method == "POST":
        form = VideoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            video = form.save(commit=False)
            video.uploaded_by = request.user  # ログイン中のユーザーを設定
            video.save()
            return redirect("jour_vie_base:home")  # リダイレクト先
    else:
        form = VideoUploadForm()
    return render(request, "video_upload.html", {"form": form})
