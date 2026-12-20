from pathlib import Path

from django.template.response import TemplateResponse
from django.utils._os import safe_join
from django.views.static import serve


def index(request):
    return TemplateResponse(request, "subtree/index.html")


def error404(request, path, document_root):
    parent_path = Path(document_root).resolve()
    child_path = Path(safe_join(document_root, path)).resolve()
    folders = [
        p for p in [child_path, *child_path.parents] if parent_path in [p, *p.parents]
    ]
    for folder in folders:
        if (folder / "200.html").is_file():
            return serve(
                request,
                (folder / "200.html").relative_to(parent_path).as_posix(),
                document_root=document_root,
            )
        if (folder / "404.html").is_file():
            response = serve(
                request,
                (folder / "404.html").relative_to(parent_path).as_posix(),
                document_root=document_root,
            )
            response.status_code = 404
            return response
    response = serve(request, "404.html", document_root=document_root)
    response.status_code = 404
    return response


def subtree(request, path="", document_root=None):
    if not document_root:
        raise RuntimeError("Document root not configured!")

    full_path = Path(safe_join(document_root, path))

    if full_path.is_file():
        # Serve directly if exists
        return serve(request, path, document_root=document_root)
    elif full_path.is_dir():
        # If path is a folder, serve index file
        if (full_path / "index.html").is_file():
            path = f"{path.rstrip('/')}/index.html".lstrip("/")
        elif (full_path / "index.htm").is_file():
            path = f"{path.rstrip('/')}/index.htm".lstrip("/")
        else:
            return error404(request, path, document_root)
        return serve(request, path, document_root=document_root)
    else:
        return error404(request, path, document_root)
