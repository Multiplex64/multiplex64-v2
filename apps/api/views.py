from django.http import JsonResponse
from django.views.decorators.http import require_safe

# Headers that are allowlisted by headers view
SAFE_HEADERS = frozenset(
    {
        # Content negotiation & client info
        "accept",
        "accept-charset",
        "accept-encoding",
        "accept-language",
        "user-agent",
        # Payload metadata
        "content-encoding",
        "content-language",
        "content-length",
        "content-type",
        "expect",
        "te",
        "trailer",
        "transfer-encoding",
        # Caching & conditional requests
        "age",
        "cache-control",
        "date",
        "expires",
        "if-match",
        "if-modified-since",
        "if-none-match",
        "if-range",
        "if-unmodified-since",
        "last-modified",
        "max-forwards",
        "pragma",
        "range",
        "vary",
        "warning",
        # Client hints & privacy signals
        "device-memory",
        "dnt",
        "downlink",
        "dpr",
        "ect",
        "rtt",
        "save-data",
        "sec-ch-prefers-color-scheme",
        "sec-ch-prefers-reduced-motion",
        "sec-ch-ua",
        "sec-ch-ua-arch",
        "sec-ch-ua-bitness",
        "sec-ch-ua-full-version-list",
        "sec-ch-ua-mobile",
        "sec-ch-ua-model",
        "sec-ch-ua-platform",
        "sec-ch-ua-platform-version",
        "sec-fetch-dest",
        "sec-fetch-mode",
        "sec-fetch-site",
        "sec-fetch-user",
        "sec-gpc",
        "sec-purpose",
        "viewport-width",
        "width",
        # Routing, CORS & connection
        "access-control-request-headers",
        "access-control-request-method",
        "connection",
        "host",
        "origin",
        "priority",
        "purpose",
        "upgrade-insecure-requests",
    }
)


@require_safe
def index(request):
    return JsonResponse({"status": "ok"})


@require_safe
def ping(request):
    return JsonResponse({"status": "ok", "message": "pong"})


@require_safe
def ip(request):
    # Return the client IP using middleware
    return JsonResponse({"ip_address": request.ip})


@require_safe
def headers(request):
    # Return client's headers
    return JsonResponse(
        {
            header: value
            for header, value in request.headers.items()
            if header.lower() in SAFE_HEADERS
        }
    )
