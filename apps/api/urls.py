from django.urls import path

from . import views

app_name = "api"
urlpatterns = [
    # path("", views.index, name="index"),
    path("ip/", views.ip, name="ip"),
    path("ping/", views.ping, name="ping"),
    path("headers/", views.headers, name="headers"),
]
