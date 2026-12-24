from django.http import Http404
from django.shortcuts import get_object_or_404
from django.template.response import TemplateResponse

from .models import Category, Post


def index(request):
    posts = Post.objects.all()
    return TemplateResponse(
        request,
        "localhost/index.html",
        {
            "posts": posts,
            "categories": Category.choices,
        },
    )


def category(request, category: int):
    try:
        category_obj = Category(category)
    except ValueError:
        raise Http404("Category does not exist")
    posts = Post.objects.filter(category=category)
    return TemplateResponse(
        request,
        "localhost/index.html",
        {
            "posts": posts,
            "category": category_obj,
            "categories": Category.choices,
        },
    )


def post(request, pk):
    post_obj = get_object_or_404(Post, pk=pk)
    category = Category(post_obj.category)
    return TemplateResponse(
        request, "localhost/post.html", {"post": post_obj, "category": category}
    )
