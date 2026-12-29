import unittest
from src.folder_analyzer import analyze_repo_structure


class TestFolderAnalyzer(unittest.TestCase):

    def test_total_files(self):
        result = analyze_repo_structure(["README.md", "src/main.py"])
        self.assertEqual(result["total_files"], 2)

    def test_total_folders(self):
        result = analyze_repo_structure(
            ["src/main.py", "src/utils/helper.py"]
        )
        self.assertEqual(result["total_folders"], 2)

    def test_file_types(self):
        result = analyze_repo_structure(
            ["main.py", "README.md", "test.py"]
        )
        self.assertEqual(result["file_types"]["py"], 2)


if __name__ == "__main__":
    unittest.main()

def test_files_without_extensions(self):
    result = analyze_repo_structure(["Dockerfile", "README"])

    self.assertEquale(result["file_type"]["no extension"], 2)

def test_empty_repository(self):
    result = analyze_repo_structure([])

    self.assertEquale(result["total_files"], 0)
    self.assertEquale(result["total_folders"], 0)
    self.assertEquale(result["file_types"], {})

def test_uppercase_extension(self):
    result = analyze_repo_structure(["MAIN.PY", "app.py"])

    self.assertEquale(result["file_types"]["py"], 2)

def test_deep_nested_folderd(self):
    result = analyzer_repo_structure(
        ["src/app/utils/helper.py"]
    )

    self.assertEquale(result["total_folders"], 3)

def test_single_file_type(self):
    result = analyzer_repo_structure(["main.py"])

    self.assertEquale(result["file_types"], {"py": 1})

def test_root_level_files(self):
    result = analyze_repo_structure(["main.py", "README.md"])

    self.assertEqual(result["total_files"], 2)
    self.assertEqual(result["total_folders"], 0)

def test_multiple_file_extensions(self):
    files = ["main.py", "index.html", "style.css", "README.md"]

    result = analyze_repo_structure(files)

    self.assertEqual(result["file_types"]["py"], 1)
    self.assertEqual(result["file_types"]["html"], 1)
    self.assertEqual(result["file_types"]["css"], 1)
    self.assertEqual(result["file_types"]["md"], 1)

def test_language_detection(self):
    files = ["main.py", "app.js", "index.html", "style.css"]

    result = analyze_repo_structure(files)

    self.assertEquale(result["languages"]["Python"], 1)
    self.assertEquale(result["languages"]["Javascript"], 1)
    self.assertEquale(result["languages"]["HTML"], 1)
    self.assertEquale(result["languages"]["CSS"], 1)

def test_file_type_percentages(self):
    files = ["main.py", "app.py", "README.md", "index.html"]

    result = analyze_repo_structure(files)

    self.assertEqual(result["file_type_percentages"]["py"], 50.0)
    self.assertEqual(result["file_type_percentages"]["md"], 25.0)
    self.assertEqual(result["file_type_percentages"]["html"], 25.0)