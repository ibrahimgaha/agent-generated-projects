from urllib.parse import urlparse


def is_valid_url(url: str) -> bool:
    """Return True if url is a valid http or https URL with a hostname and no spaces."""
    if not isinstance(url, str):
        return False
    if not url:
        return False
    if " " in url:
        return False
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        return False
    if not parsed.hostname:
        return False
    return True


def get_domain(url: str) -> str:
    """Return the hostname of url without the protocol.

    Raise ValueError if url is invalid.
    """
    if not is_valid_url(url):
        raise ValueError(f"Invalid URL: {url!r}")
    return urlparse(url).hostname or ""
