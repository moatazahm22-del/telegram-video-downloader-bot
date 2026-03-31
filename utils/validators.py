import re
from urllib.parse import urlparse
from config import SUPPORTED_DOMAINS


def is_supported_url(text):
    if not text or len(text) > 4000:
        return False
    if not re.match(r'^https?://', text.strip(), re.I):
        return False
    try:
        host = urlparse(text.strip()).netloc.lower()
    except Exception:
        return False
    return any(domain in host for domain in SUPPORTED_DOMAINS)
