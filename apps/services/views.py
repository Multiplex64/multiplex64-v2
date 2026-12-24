from django.http import Http404
from django.template import TemplateDoesNotExist, loader
from django.template.response import TemplateResponse


def index(request):
    return TemplateResponse(request, "services/index.html")


def service(request, template_name):
    if template_name == "index":
        raise Http404("Template does not exist")

    full_path = f"services/{template_name}.html"

    try:
        loader.get_template(full_path)
    except TemplateDoesNotExist:
        raise Http404("Template does not exist")
    return TemplateResponse(request, full_path)
