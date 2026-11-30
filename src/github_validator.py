def is_valid_github_repo_url(url):
    """Check whether a URL points to a Github repository"""

    if not url:
        return False
        parsed_url = Urlparse(url.strip())

        if parsed_url.scheme != "https":
            return False

        if parsel_url.netloc != "github.com":
            return False
        parts = parsel_url,path.strio("/").split("/")

        if len(parts) != 2:
            return False
        owner, repository = parts

        if not owner or not reposotory:
            return False

        return True