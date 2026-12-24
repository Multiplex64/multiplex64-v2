"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from pathlib import Path

from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.template.response import TemplateResponse
from django.urls import include, path, re_path
from django.views.generic.base import RedirectView
from django.views.static import serve

import apps.localhost.views
import config.settings
from apps.feedback.sitemaps import FeedbackIndexSitemap
from apps.home.sitemaps import HomeIndexSitemap, HomePagesSitemap
from apps.services.sitemaps import ServicesIndexSitemap, ServicesPagesSitemap
from apps.tools.sitemaps import ToolsIndexSitemap, ToolsPagesSitemap

# from apps.pricing.sitemaps import PricingIndexSitemap

BASE_DIR = Path(__file__).resolve().parent.parent

# Permanent redirects
redirect_redirects = {
    "future-plans": "/roadmap/",
    "text-repeater": "/tools/text-repeater/",
    "html-playground": "/tools/html-playground/",
    "base-converter": "/tools/base-converter/",
    "number-analyzer": "/tools/number-analyzer/",
    "text-effects": "/tools/text-effects/",
    "time-difference": "/tools/time-difference/",
}


def custom404(request, exception=None):
    if request.path.startswith(("/localhost/", "/localhost:")):
        return TemplateResponse(request, "localhost/404.html", status=404)
    return TemplateResponse(request, "404.html", status=404)


def custom403(request, exception=None):
    return TemplateResponse(request, "403.html", status=403)


def custom500(request):
    return TemplateResponse(request, "500.html", status=500)


# Sitemaps
sitemaps = {
    "home-index": HomeIndexSitemap,
    "home-pages": HomePagesSitemap,
    "tools-index": ToolsIndexSitemap,
    "tools-pages": ToolsPagesSitemap,
    "services-index": ServicesIndexSitemap,
    "services-pages": ServicesPagesSitemap,
    # "pricing-index": PricingIndexSitemap,
    "feedback-index": FeedbackIndexSitemap,
}

# URL patterns
urlpatterns = [
    # General Directories
    path("", include("apps.home.urls")),
    path("api/", include("apps.api.urls")),
    path("tools/", include("apps.tools.urls")),
    path("services/", include("apps.services.urls")),
    path("localhost/", include("apps.localhost.urls")),
    path("localhost:<int:category>/", apps.localhost.views.category, name="localhost"),
    path("alt/", include("apps.subtree.urls")),
    path("feedback/", include("apps.feedback.urls")),
    # path("pricing/", include("apps.pricing.urls")),
    # Sitemaps
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
    # Permanent Redirects
    *[
        re_path(rf"^{old_path}/?$", RedirectView.as_view(url=new_path, permanent=True))
        for old_path, new_path in redirect_redirects.items()
    ],
    # System/secret directories
    path(str(config.settings.SECRET_DIR) + "admin/", admin.site.urls),
    path(str(config.settings.SECRET_DIR) + "update/", include("apps.updater.urls")),
]

# Add static file handler when whitenoise is disabled
if config.settings.WHITENOISE_DISABLE:
    # Add static file serving at root in development server, disable in prod
    urlpatterns.append(
        re_path(
            r"^(?P<path>(?:\.well-known/[\w\-\/\.]+|[\w\-\.]+))$",
            serve,
            {"document_root": BASE_DIR / "static_root"},
        )
    )

handler404 = custom404
handler403 = custom403
handler500 = custom500
