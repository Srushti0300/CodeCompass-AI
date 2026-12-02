
import requests


def get_repo_files(owner, repository):
    url = f"https://api.github.com/repos/{owner}/{repository}/git/trees/HEAD"

    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        return []

    data = response.json()

    files = []

    for item in data.get("tree", []):
        if item["type"] == "blob":
            files.append(item["path"])

    return files
