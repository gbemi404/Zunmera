"""Fail-closed configuration checks for WhatsApp Cloud API webhooks.

This module validates deployment metadata only.  It never contacts Meta,
opens a database connection, or logs configuration values.
"""

from ipaddress import ip_address
import re
from urllib.parse import urlsplit


WEBHOOK_PATH = "/webhooks/whatsapp"
REQUIRED_IDENTIFIERS = (
    "META_APP_ID",
    "META_WHATSAPP_BUSINESS_ACCOUNT_ID",
    "META_WHATSAPP_PHONE_NUMBER_ID",
)
REQUIRED_SECRETS = (
    "META_WHATSAPP_VERIFY_TOKEN",
    "META_APP_SECRET",
)


class WhatsAppConfigurationError(RuntimeError):
    """Raised without including secret configuration values."""


def is_public_https_callback_url(value):
    """Accept only a canonical public HTTPS URL for this webhook endpoint."""
    if not isinstance(value, str) or not value or value.strip() != value:
        return False
    try:
        parsed = urlsplit(value)
        hostname = parsed.hostname
        if (
            parsed.scheme != "https"
            or not hostname
            or parsed.username is not None
            or parsed.password is not None
            or parsed.path != WEBHOOK_PATH
            or parsed.query
            or parsed.fragment
            or parsed.port not in (None, 443)
        ):
            return False
    except ValueError:
        return False

    normalized_host = hostname.rstrip(".").lower()
    if (
        not normalized_host
        or normalized_host == "localhost"
        or normalized_host.endswith(".localhost")
        or "." not in normalized_host
    ):
        return False
    try:
        ip_address(normalized_host)
    except ValueError:
        return True
    return False


def validate_whatsapp_webhook_configuration(environ):
    """Validate all values needed before exposing the public webhook route.

    Values remain opaque: callers receive no secret-bearing result and errors
    identify only missing or malformed configuration names.
    """
    if not hasattr(environ, "get"):
        raise TypeError("Environment mapping required")

    if environ.get("ZUNMERA_WHATSAPP_WEBHOOK_ENABLED") != "true":
        raise WhatsAppConfigurationError("WhatsApp webhook is not enabled")

    missing = [
        name
        for name in REQUIRED_SECRETS + REQUIRED_IDENTIFIERS
        if not isinstance(environ.get(name), str) or not environ[name].strip()
    ]
    if missing:
        raise WhatsAppConfigurationError(
            "WhatsApp webhook configuration missing: " + ", ".join(missing)
        )

    invalid_ids = [
        name
        for name in REQUIRED_IDENTIFIERS
        if not environ[name].isdigit() or len(environ[name]) > 32
    ]
    if invalid_ids:
        raise WhatsAppConfigurationError(
            "WhatsApp account identifiers must be numeric: "
            + ", ".join(invalid_ids)
        )

    callback_url = environ.get("ZUNMERA_WHATSAPP_WEBHOOK_URL")
    if not is_public_https_callback_url(callback_url):
        raise WhatsAppConfigurationError(
            "ZUNMERA_WHATSAPP_WEBHOOK_URL must be a public HTTPS URL ending "
            "in " + WEBHOOK_PATH
        )

    return True


def validate_whatsapp_outbound_configuration(environ, *, require_access_token=True):
    """Validate explicit outbound-only configuration without sending anything."""
    validate_whatsapp_webhook_configuration(environ)
    if environ.get("ZUNMERA_WHATSAPP_OUTBOUND_ENABLED") != "true":
        raise WhatsAppConfigurationError("WhatsApp outbound messaging is not enabled")
    version = environ.get("META_WHATSAPP_GRAPH_API_VERSION")
    token = environ.get("META_WHATSAPP_ACCESS_TOKEN")
    if require_access_token and (not isinstance(token, str) or not token.strip()):
        raise WhatsAppConfigurationError(
            "WhatsApp outbound configuration missing: META_WHATSAPP_ACCESS_TOKEN"
        )
    if not isinstance(version, str) or not re.fullmatch(r"v[1-9][0-9]*\.[0-9]+", version):
        raise WhatsAppConfigurationError(
            "META_WHATSAPP_GRAPH_API_VERSION must use the vNN.N form"
        )
    return True
