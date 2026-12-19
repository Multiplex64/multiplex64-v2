from pathlib import Path

from django.shortcuts import render
from django.utils._os import safe_join
from django.views.static import serve


def index(request):
    return render(request, "subtree/index.html")


def subtree(request, path="", document_root=None):
    if not document_root:
        raise RuntimeError("Document root not configured!")

    full_path = Path(safe_join(document_root, path))

    # If the request points to a directory (like "" or "about/"), serve index.html
    if full_path.is_dir():
        path = f"{path.rstrip('/')}/index.html".lstrip("/")

    return serve(request, path, document_root=document_root)