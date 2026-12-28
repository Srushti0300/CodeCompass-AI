from src.folder_analyzer import analyze_repo_structure


def generate_repo_summary(repo_info, file_paths):

    if repo_info is None:
        return None

    structure = analyze_repo_structure(file_paths)

    return {
            "name": repo_info.get("name"),
            "description": repo_info.get("description"),
            "stars": repo_info.get("stars"),
            "language": repo_info.get("language"),
            "total_files": structure["total_files"],
            "total_folders": structure["total_folders"],
            "file_types": structure["file_types"],
            "languages": structure["languages"],
            "language_label": repo_info.get("language") or "Not specified"
        }