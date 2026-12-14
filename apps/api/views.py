from django.http import JsonResponse
from django.views.decorators.http import require_GET


def index(request):
    return JsonResponse({"status": "ok"})


@require_GET
def ping(request):
    return JsonResponse({"status": "ok", "message": "pong"})


@require_GET
def ip(request):
    return JsonResponse({"ip_address": request.ip})
