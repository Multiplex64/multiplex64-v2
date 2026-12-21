import datetime
import ipaddress
import json
import logging
import time
import urllib.parse

from django.conf import settings
from django.http import JsonResponse
from django.template.response import TemplateResponse
from django.utils.crypto import salted_hmac

from .utils import extract_blocks, uuid7

plaintext_logger = logging.getLogger("plaintext_request_logger")
json_logger = logging.getLogger("json_request_logger")

REDACTED_QUERY_PARAMS = {
    # Authentication & Secrets
    "password",
    "passwd",
    "pwd",
    "secret",
    "secret_key",
    "api_key",
    "apikey",
    "access_token",
    "refresh_token",
    "id_token",
    "token",
    "auth",
    "authorization",
    "bearer",
    "jwt",
    "key",
    "private_key",
    "client_secret",
    "signature",
    "sig",
    # Session & CSRF
    "session",
    "sessionid",
    "session_id",
    "csrftoken",
    "csrf_token",
    "csrfmiddlewaretoken",
    # OAuth / SSO / Magic Links
    "code",
    "state",
    "nonce",
    "magic_link",
    "reset_token",
    "verification_token",
    "invite_token",
    "otp",
    "pin",
    # Personally Identifiable Information (PII)
    "email",
    "e-mail",
    "mail",
    "phone",
    "phone_number",
    "mobile",
    "ssn",
    "social_security",
    "dob",
    "date_of_birth",
    "birth_date",
    "address",
    "street",
    "zip",
    "zipcode",
    "postal_code",
    "first_name",
    "last_name",
    "full_name",
    "username",
    # Financial & Billing
    "card",
    "card_number",
    "cc",
    "cvv",
    "cvc",
    "exp",
    "expiry",
    "iban",
    "account_number",
    "routing_number",
    "tax_id",
}


def sanitize_path(value: str | None) -> str:
    """Remove newlines to prevent errors in logs"""
    if not value:
        return ""
    return value.replace("\r", "\\r").replace("\n", "\\n")


def sanitize_query_string(query_dict) -> str:
    """Remove sensitive info"""
    if not query_dict:
        return ""
    sanitized = {
        k: ["[REDACTED]"] if k.lower() in REDACTED_QUERY_PARAMS else v
        for k, v in query_dict.lists()
    }
    return urllib.parse.urlencode(sanitized, doseq=True)


class RequestUUIDMiddleware:
    """Middleware to generate a UUID for each request"""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request_id = str(uuid7())

        request.id = request_id

        response = self.get_response(request)

        # Return the UUID in the response headers
        response["X-Request-ID"] = request_id
        return response


class IpAddressMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Only honor forwarded IP headers from explicitly trusted proxies.
        remote_addr = request.META.get("REMOTE_ADDR")
        client_ip = remote_addr
        if remote_addr in getattr(settings, "TRUSTED_PROXY_IPS", []):
            for header in ("HTTP_X_REAL_IP", "HTTP_X_FORWARDED_FOR"):
                value = request.META.get(header)
                if not value:
                    continue
                candidate = (
                    value.strip()
                    if header == "HTTP_X_REAL_IP"
                    else value.split(",")[-1].strip()
                )
                try:
                    ipaddress.ip_address(candidate)
                    client_ip = candidate
                    break
                except ValueError:
                    continue
        request.ip = client_ip

        response = self.get_response(request)
        return response


class RequestLoggingMiddleware:
    """Log all HTTP requests to both human readable .log file and machine readable .jsonl file"""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Start timer before processing the request
        start_time = time.monotonic()
        utc_time = (
            datetime.datetime.now()
            .astimezone(datetime.UTC)
            .isoformat()
            .replace("+00:00", "Z")
        )

        # Get request size
        raw_content_length = request.META.get("CONTENT_LENGTH")
        request_size = (
            int(raw_content_length)
            if raw_content_length and raw_content_length.isdigit()
            else 0
        )

        response = None
        exc_info = None
        try:
            response = self.get_response(request)
            return response
        except Exception as exc:
            exc_info = {"type": type(exc).__name__, "message": str(exc)}
            raise
        finally:
            duration_us = round((time.monotonic() - start_time) * 1_000_000)
            status_code = response.status_code if response else 500

            resolver = getattr(request, "resolver_match", None)
            view_name = getattr(resolver, "view_name", None)
            route = getattr(resolver, "route", None)

            user = getattr(request, "user", None)
            if user is not None and user.is_authenticated:
                user_name = user.username
                user_id = user.id
            else:
                user_name = "Anonymous"
                user_id = None

            session = getattr(request, "session", None)
            session_key = getattr(session, "session_key", None)
            hashed_session_id = (
                salted_hmac("request-log-session", session_key).hexdigest()
                if session_key
                else None
            )

            if response is None:
                response_size = 0
                response_content_type = None
            elif response.streaming:
                response_size = -1
                response_content_type = response.get("Content-Type")
            else:
                response_size = len(response.content)
                response_content_type = response.get("Content-Type")

            safe_query = sanitize_query_string(request.GET)
            safe_path = sanitize_path(request.path)
            full_safe_path = f"{safe_path}?{safe_query}" if safe_query else safe_path
            plaintext_logger.info(
                f"{(request.ip or '-').ljust(15)} "
                f"{status_code} "
                f"{request.method[:3]} "
                f"{full_safe_path} - "
                f"{user_name} "
                f"{duration_us}us"
            )

            log_payload = {
                "timestamp": utc_time,
                "request_id": getattr(request, "id", None),
                "view": view_name,
                "route": route,
                "request": {
                    "scheme": request.scheme,
                    "method": request.method,
                    "path": request.path,
                    "query": safe_query or None,
                    "ip": request.ip,
                    "size": request_size,
                    "content_type": request.content_type or None,
                    "user_id": user_id,
                    "session_id": hashed_session_id,
                    "referer": request.headers.get("Referer"),
                    "user_agent": request.headers.get("User-Agent"),
                },
                "response": {
                    "status_code": status_code,
                    "size": response_size,
                    "content_type": response_content_type,
                    "duration_us": duration_us,
                },
            }

            if exc_info:
                log_payload["error"] = exc_info

            json_logger.info(json.dumps(log_payload, separators=(",", ":")))


class PartialRefreshMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.headers.get("X-Partial-Request") == "true" and isinstance(
            response, TemplateResponse
        ):
            template_name = response.template_name
            # TemplateResponse.template_name can sometimes be a list/tuple
            if isinstance(template_name, (list, tuple)):
                template_name = template_name[0]

            if isinstance(template_name, str):
                blocks = extract_blocks(
                    template_name=template_name,
                    context_dict=response.context_data,
                    request=request,
                )
                return JsonResponse(blocks, status=response.status_code)
        return response
