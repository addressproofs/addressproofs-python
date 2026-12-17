# Hand-written (kept on regeneration via .openapi-generator-ignore).
"""Check the AddressProofs-Signature header of a webhook request.

The header is ``t=<unix seconds>,v1=<hex HMAC-SHA256 of "<t>.<raw body>">``,
keyed with your webhook secret.
"""
import hashlib
import hmac
import time
from typing import Optional, Union


def verify_webhook(
    raw_body: Union[bytes, str],
    header: Optional[str],
    secret: str,
    tolerance_seconds: int = 300,
    now: Optional[int] = None,
) -> bool:
    """True when ``header`` is a valid, recent signature of ``raw_body``.

    Pass the body exactly as received: parsing and re-serialising JSON changes the bytes.
    """
    parts = {}
    for part in (header or "").split(","):
        key, sep, value = part.partition("=")
        if sep:
            parts[key.strip()] = value.strip()
    try:
        t = int(parts.get("t", ""))
    except ValueError:
        return False
    v1 = parts.get("v1", "")
    if len(v1) != 64:
        return False
    current = int(time.time()) if now is None else now
    if abs(current - t) > tolerance_seconds:
        return False
    body = raw_body.encode("utf-8") if isinstance(raw_body, str) else raw_body
    expected = hmac.new(secret.encode("utf-8"), f"{t}.".encode("utf-8") + body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, v1)
