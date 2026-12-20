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
    rel_path = path.strip("/")

    if full_path.is_file():
        return serve(request, rel_path, document_root=document_root)

    if full_path.is_dir():
        for index in ("index.html", "index.htm"):
            if (full_path / index).is_file():
                target = (Path(rel_path) / index).as_posix()
                return serve(request, target, document_root=document_root)
        return error404(request, path, document_root)

    for suffix in (".html", ".htm"):
        target = full_path.with_suffix(suffix)
        if Path(target).is_file():
            return serve(request, f"{rel_path}{suffix}", document_root=document_root)

    return error404(request, path, document_root)
