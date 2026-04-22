import re
from urllib.parse import urlparse


def has_https(url: str) -> int:
    return 1 if url.lower().startswith("https://") else 0


def has_www(url: str) -> int:
    return 1 if "www." in url.lower() else 0


def contains_ip(url: str) -> int:
    domain = get_domain(url)
    return 1 if re.match(r"^(\d{1,3}\.){3}\d{1,3}$", domain) else 0


def count_special_chars(url: str) -> int:
    return len(re.findall(r"[^a-zA-Z0-9]", url))


def count_digits(url: str) -> int:
    return len(re.findall(r"\d", url))


def count_letters(url: str) -> int:
    return len(re.findall(r"[a-zA-Z]", url))


def get_domain(url: str) -> str:
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "http://" + url
    parsed = urlparse(url)
    return parsed.netloc.lower()


def get_url_length(url: str) -> int:
    return len(url)


def get_subdomain_count(url: str) -> int:
    domain = get_domain(url)
    return domain.count('.')


def count_urls_features(url: str) -> dict:
    features = {
        "length": get_url_length(url),
        "count_at": url.count("@"),
        "count_hyphen": url.count("-"),
        "count_underscore": url.count("_"),
        "count_question": url.count("?"),
        "count_equals": url.count("="),
        "count_dot": url.count("."),
        "count_slash": url.count("/"),
        "count_digits": count_digits(url),
        "count_letters": count_letters(url),
        "count_special": count_special_chars(url),
        "has_https": has_https(url),
        "has_www": has_www(url),
        "domain_length": len(get_domain(url)),
        "subdomain_count": get_subdomain_count(url),
        "contains_ip": contains_ip(url),
    }
    return features


def extract_features(url: str) -> list:
    f = count_urls_features(url)
    return [
        f["length"],
        f["count_at"],
        f["count_hyphen"],
        f["count_underscore"],
        f["count_question"],
        f["count_equals"],
        f["count_dot"],
        f["count_slash"],
        f["count_digits"],
        f["count_letters"],
        f["count_special"],
        f["has_https"],
        f["has_www"],
        f["domain_length"],
        f["subdomain_count"],
        f["contains_ip"],
    ]
