from django.conf import settings
from django.urls import path, re_path

from . import views

STATIC_SITE_DIR = settings.BASE_DIR / "hosted"

app_name = "subtree"
urlpatterns = [
    path("", views.index, name="index"),
    re_path(
        r"^(?P<path>.*)$",
        views.subtree,
        {"document_root": STATIC_SITE_DIR},
    ),
]
