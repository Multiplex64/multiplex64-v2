from django.http import Http404
from django.shortcuts import render
from django.template import TemplateDoesNotExist


def index(request):
    return render(request, "services/index.html")


def service(request, template_name):
    if template_name == "index":
        raise Http404("Template does not exist")

    full_path = f"services/{template_name}.html"

    try:
        return render(request, full_path)
    except TemplateDoesNotExist:
        raise Http404("Template does not exist")
