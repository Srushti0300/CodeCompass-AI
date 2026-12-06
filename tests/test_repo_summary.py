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