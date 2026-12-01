
import unittest
from unittest.mock import patch, Mock

from src.repo_info import get_repo_info


class TestRepoInfo(unittest.TestCase):

    @patch("src.repo_info.requests.get")
    def test_get_repo_info(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "full_name": "python/cpython",
            "description": "Python programming language",
            "stargazers_count": 100,
            "language": "Python",
        }

        mock_get.return_value = mock_response

        result = get_repo_info("python", "cpython")

        self.assertEqual(result["name"], "python/cpython")
        self.assertEqual(result["stars"], 100)
        self.assertEqual(result["language"], "Python")


if __name__ == "__main__":
    unittest.main()
