from django.shortcuts import redirect
from django.template.response import TemplateResponse

from .forms import FeedbackForm


def feedback(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("feedback:success")
    else:
        form = FeedbackForm()

    return TemplateResponse(request, "feedback/feedback.html", {"form": form})


def success(request):
    return TemplateResponse(request, "feedback/success.html")
