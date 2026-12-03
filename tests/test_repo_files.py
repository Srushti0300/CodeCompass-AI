
import unittest
from unittest.mock import patch, Mock

from src.repo_files import get_repo_files


class TestRepoFiles(unittest.TestCase):

    @patch("src.repo_files.requests.get")
    def test_get_repo_files(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "tree": [
                {"path": "README.md", "type": "blob"},
                {"path": "src/main.py", "type": "blob"},
                {"path": "src", "type": "tree"},
            ]
        }

        mock_get.return_value = mock_response

        result = get_repo_files("owner", "repo")

        self.assertEqual(result, ["README.md", "src/main.py"])


if __name__ == "__main__":
    unittest.main()
