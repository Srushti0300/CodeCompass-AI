def analyze_repo_structure(file_paths):
    folders = set()
    file_types = {}

    language_map = {
        "py": "Python",
        "js": "JavaScript",
        "ts": "TypeScript",
        "java": "Java",
        "cpp": "C++",
        "c": "C",
        "html": "HTML",
        "css": "CSS",
        "php": "PHP",
        "rb": "Ruby",
        "go": "Go",
        "rs": "Rust"
    }

    languages = {}

    for path in file_paths:
        parts = path.strip("/").split("/")

        for i in range(1, len(parts)):
            folders.add("/".join(parts[:i]))

        filename = parts[-1]

        if "." in filename:
            extension = filename.rsplit(".", 1)[1].lower()
        else:
            extension = "no extension"

        file_types[extension] = file_types.get(extension, 0) + 1

        if extension in language_map:
            language = language_map[extension]
            languages[language] = languages.get(language, 0) + 1

    return {
        "total_files": len(file_paths),
        "total_folders": len(folders),
        "folders": sorted(folders),
        "file_types": file_types,
        "languages": languages
    }