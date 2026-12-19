from django.http import Http404
from django.shortcuts import get_object_or_404, render

from .models import Category, Post


def index(request):
    posts = Post.objects.all()
    return render(request, "localhost/index.html", {"posts": posts})


def category(request, category: int):
    try:
        category_obj = Category(category)
    except ValueError:
        raise Http404("Category does not exist")
    posts = Post.objects.filter(category=category)
    return render(
        request, "localhost/index.html", {"posts": posts, "category": category_obj}
    )


def post(request, pk):
    post_obj = get_object_or_404(Post, pk=pk)
    category = Category(post_obj.category)
    return render(request, "localhost/post.html", {"post": post_obj, "category": category})
