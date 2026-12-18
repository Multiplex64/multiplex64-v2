from django.urls import path

from . import views

app_name = "services"
urlpatterns = [
    path("", views.index, name="index"),
    path("<path:template_name>/", views.service, name="service"),
]
