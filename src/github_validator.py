
from urllib.parse import urlparse


def is_valid_github_repo_url(url):
    """Check whether a URL points to a GitHub repository."""

    if not url:
        return False

    parsed_url = urlparse(url.strip())

    if parsed_url.scheme != "https":
        return False

    if parsed_url.netloc != "github.com":
        return False

    parts = parsed_url.path.strip("/").split("/")

    if len(parts) != 2:
        return False

    owner, repository = parts

    if not owner or not repository:
        return False

    return True
