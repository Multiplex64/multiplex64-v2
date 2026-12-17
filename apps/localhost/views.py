from django.shortcuts import get_object_or_404, render

from .models import Post


def index(request):
    posts = Post.objects.all()
    return render(request, "localhost/index.html", {"posts": posts})


def category(request, category):
    posts = Post.objects.filter(category=category)
    return render(request, "localhost/index.html", {"posts": posts})


def post(request, pk):
    post_obj = get_object_or_404(Post, pk=pk)
    return render(request, "localhost/post.html", {"post": post_obj})
