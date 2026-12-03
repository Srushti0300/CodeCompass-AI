
import unittest
from unittest.mock import patch, Mock

from src.file_reader import read_repo_file


class TestFileReader(unittest.TestCase):

    @patch("src.file_reader.requests.get")
    def test_read_file(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = "print('Hello World')"

        mock_get.return_value = mock_response

        result = read_repo_file(
            "python", "cpython", "README.md"
        )

        self.assertEqual(result, "print('Hello World')")


if __name__ == "__main__":
    unittest.main()
