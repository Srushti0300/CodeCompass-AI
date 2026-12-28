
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

        result = generate_repo_summary(repo_info, ["README.md", "src/main.py"])

        self.assertEqual(result["name"], "python/cpython")
        self.assertEqual(result["total_files"], 2)
        self.assertEqual(result["total_folders"], 1)

    def test_missing_repo_info(self):
        self.assertIsNone(generate_repo_summary(None, []))

    def test_empty_file_list(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 0,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEqual(result["total_files"], 0)
        self.assertEqual(result["total_folders"], 0)

    def test_language_label(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 0,
            "language": None
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEqual(result["language_label"], "Not specified")

    def test_empty_description(self):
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

        result = generate_repo_summary(
            repo_info,
            ["src/main.py", "src/utils/helper.py"]
        )

        self.assertEqual(result["total_folders"], 2)

    def test_file_type_distribution(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 0,
            "language": "Python"
        }

        result = generate_repo_summary(
            repo_info,
            ["main.py", "app.py", "README.md"]
        )

        self.assertEqual(result["file_types"]["py"], 2)
        self.assertEqual(result["file_types"]["md"], 1)

    def test_zero_stars(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 0,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEqual(result["stars"], 0)

    def test_repository_name(self):
        repo_info = {
            "name": "my-project",
            "description": "Test",
            "stars": 10,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEqual(result["name"], "my-project")

    def test_repository_description(self):
        repo_info = {
            "name": "my-project",
            "description": "An AI code assistant",
            "stars": 10,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEqual(result["description"], "An AI code assistant")

    def test_repository_stars(self):
        repo_info = {
            "name": "my-project",
            "description": "Test project",
            "stars": 150,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEqual(result["stars"], 150)

    def test_repository_language(self):
        repo_info = {
            "name": "my-project",
            "description": "Test project",
            "stars": 25,
            "language": "Python"
        }

        result = generate_repo_summary(repo_info, [])

        self.assertEqual(result["language"], "Python")

    def test_repository_file_count(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 5,
            "language": "Python"
        }

        result = generate_repo_summary(
            repo_info,
            ["main.py", "README.md", "requirements.txt"]
        )

        self.assertEqual(result["total_files"], 3)

    def test_detected_languages_in_summary(self):
        repo_info = {
            "name": "test/repo",
            "description": "Test",
            "stars": 10,
            "language": "Python"
        }

        result = generate_repo_summary(
            repo_info,
            ["main.py", "app.js", "index.html"]
        )

        self.assertEqual(result["languages"]["Python"], 1)
        self.assertEqual(result["languages"]["JavaScript"], 1)
        self.assertEqual(result["languages"]["HTML"], 1)


if __name__ == "__main__":
    unittest.main()
