import pytest

from url_validator import get_domain, is_valid_url


def test_valid_http_url():
    assert is_valid_url("http://example.com") is True


def test_valid_https_url():
    assert is_valid_url("https://example.com/page?query=1") is True


def test_missing_protocol():
    assert is_valid_url("example.com") is False


def test_empty_url():
    assert is_valid_url("") is False


def test_url_containing_spaces():
    assert is_valid_url("http://example.com/path with space") is False


def test_invalid_hostname():
    assert is_valid_url("http://") is False
    assert is_valid_url("http:// .com") is False


def test_domain_extraction():
    assert get_domain("https://example.com/path") == "example.com"


def test_get_domain_raises_value_error():
    with pytest.raises(ValueError):
        get_domain("ftp://example.com")
    with pytest.raises(ValueError):
        get_domain("")
    with pytest.raises(ValueError):
        get_domain("http://example.com/bad space")


def test_get_domain_http_no_protocol_in_result():
    assert get_domain("http://sub.example.org:8080/a") == "sub.example.org"
