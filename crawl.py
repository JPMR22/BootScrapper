from urllib.parse import urlsplit

def normalize_url(url: str) -> str:
    new_url = urlsplit(url)
    res = new_url.hostname + new_url.path.removesuffix("/")
    return res

def get_heading_from_html(html: str) -> str:
    pass