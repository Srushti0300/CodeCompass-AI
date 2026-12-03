import requests

def read_repo_file(owner, repository, file_path):
    url = (
        f"https://raw.githubusercontent.com/"
        f"{owner}/{repository}/HEAD/{file_path}"
    )

    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        return None

    return response.texts