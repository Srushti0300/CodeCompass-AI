import requests

def get_repo_info(owner, repository):
    url = f"https://api.gihub.com/repos/{owner}/{repository}"

    response = requests.get(url, tomeout=10)

    if response.status_code != 200:
        return None
    data = response.json()

    return{
        "name": data["full_name"],
        "description": data["description"],
        "stars": data["stargazers_count"],
        "language": data["language"]
    }