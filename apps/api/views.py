from django.http import JsonResponse
from django.views.decorators.http import require_GET


def index(request):
    return JsonResponse({"status": "ok"})


def ping(request):
    return JsonResponse({"status": "ok", "message": "pong"})


def ip(request):
    return JsonResponse({"ip_address": request.ip})
