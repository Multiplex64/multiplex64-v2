from django.template.response import TemplateResponse


def index(request):
    return TemplateResponse(request, "home/index.html")


def about(request):
    return TemplateResponse(request, "home/about.html")


def contact(request):
    return TemplateResponse(request, "home/contact.html")


def roadmap(request):
    return TemplateResponse(request, "home/roadmap.html")


def changelog(request):
    return TemplateResponse(request, "home/changelog.html")
