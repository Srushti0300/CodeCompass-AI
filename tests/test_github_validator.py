
import unittest

from src.github_validator import is_valid_github_repo_url


class TestGitHubValidator(unittest.TestCase):

    def test_valid_repository_url(self):
        url = "https://github.com/python/cpython"
        self.assertTrue(is_valid_github_repo_url(url))

    def test_invalid_website(self):
        url = "https://google.com"
        self.assertFalse(is_valid_github_repo_url(url))

    def test_empty_url(self):
        self.assertFalse(is_valid_github_repo_url(""))

    def test_invalid_url_format(self):
        url = "github.com/python/cpython"
        self.assertFalse(is_valid_github_repo_url(url))

    def test_invalid_github_username(self):
        result = is_valid_github_repo_url("https://github.com/")
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
