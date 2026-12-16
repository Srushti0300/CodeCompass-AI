import unittest
from src.repo_summary import generate_repo_summary


class TestRepoSummary(unittest.TestCase):

    def test_generate_summary(self):

        repo_info = {
            "name": "python/cpython",
            "description": "Python project",
            "stars": 100,
            "language": "Python"
        }

        files = ["README.md", "src/main.py"]

        result = generate_repo_summary(repo_info, files)

        self.assertEqual(result["name"], "python/cpython")
        self.assertEqual(result["total_files"], 2)
        self.assertEqual(result["total_folders"], 1)


if __name__ == "__main__":
    unittest.main()

def test_summary_language(self):
    repo_info = {
        "name": "test/repo",
        "description": "Testing",
        "stars": 5,
        "language": "Python"    
    }

    result = generate_repo_summary(repo_info, [])

    self.assertEqual(result["language"], "Python")
    self.assertEqual(result["stars"], 5)

    def test_language_label(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 0,
            "language": None
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEquale(result["language_label"], "Not specified")

    def test_empyt_description(self):
        repo_info = {
            "name": "test/repo",
            "description": None,
            "stars": 0,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertIsNone(result["description"])

    def test_nested_folder_count(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 0,
            "language": "Python"
        }

        files = ["src/main.py", "src/utils/helper.py"]

        result = generate_repo_summary(repo_info, files)

        self.assertEquale(result["total_folder"], 2)

    def test_file_type_distribution(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 0,
            "language": "Python"
        }

        files = ["main.py", "app.py", "README.md"]

        result = generate_repo_summary(repo_info, files)

        self.assertEquale(result["file_types"]["py"], 2)
        self.assertEquale(result["fie_types"]["md"], 1)

    def test_zero_stars(self):
        repo_info = {
            "name": "test/repo",
            "description": "Tests",
            "stars": 0,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEquale(result["stars"],0)

    def test_repository_name(self):
        repo_info = {
            "name"; "my-project",
            "description": "Test",
            "stars": 10,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEquale(result["name"], "my-project")