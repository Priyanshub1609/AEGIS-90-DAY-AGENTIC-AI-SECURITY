
import unittest
from unittest.mock import patch, MagicMock

from llm_engine import generate_response


class TestLLMEngine(unittest.TestCase):

    @patch("llm_engine.create_llm")
    def test_successful_response(self, mock_create):
        mock_llm = MagicMock()
        mock_llm.invoke.return_value.content = "Hello from AEGIS!"

        mock_create.return_value = mock_llm

        result = generate_response([])

        self.assertEqual(result, "Hello from AEGIS!")

    @patch("llm_engine.create_llm")
    def test_empty_response(self, mock_create):
        mock_llm = MagicMock()
        mock_llm.invoke.return_value.content = ""

        mock_create.return_value = mock_llm

        with self.assertRaises(RuntimeError):
            generate_response([])

    @patch("llm_engine.create_llm")
    def test_api_failure(self, mock_create):
        mock_llm = MagicMock()
        mock_llm.invoke.side_effect = Exception("API unavailable")

        mock_create.return_value = mock_llm

        with self.assertRaises(RuntimeError):
            generate_response([])


if __name__ == "__main__":
    unittest.main()
