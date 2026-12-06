from src.folder_analyzer import analyze_repo_structure

def generate_repo_summary(repo_info, file_path):

    if repo_info is None:
        return None

    structure = analyze_repo_structure(file_path)

    return {
        "name": repo_info.get("name"),
        "description": repo_info.get("description"),
        "stars": repo_info.get("stars"),
        "language": repo_info.get("language"),
        "toyal_files": structure["total_files"],
        "total_folders": structure["total_folders"]
    }