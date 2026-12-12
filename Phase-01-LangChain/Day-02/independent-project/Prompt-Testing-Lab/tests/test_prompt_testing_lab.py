
import unittest
from unittest.mock import patch, MagicMock

from test_cases import TEST_CASES
from prompt_manager import create_prompt_templates, format_prompt
from evaluator import extract_response_text, evaluate_response


class TestPromptTestingLab(unittest.TestCase):

    def test_five_test_cases_exist(self):
        self.assertEqual(len(TEST_CASES), 5)

    def test_test_case_ids_are_unique(self):
        ids = [case["id"] for case in TEST_CASES]
        self.assertEqual(len(ids), len(set(ids)))

    def test_two_prompt_templates_exist(self):
        prompts = create_prompt_templates()
        self.assertIn("Basic Prompt", prompts)
        self.assertIn("Structured Prompt", prompts)

    def test_prompt_formatting(self):
        prompts = create_prompt_templates()
        messages = format_prompt(
            prompts["Basic Prompt"],
            "Explain Python."
        )
        self.assertTrue(len(messages.messages) > 0)

    def test_extract_string_response(self):
        result = extract_response_text("Hello AEGIS")
        self.assertEqual(result, "Hello AEGIS")

    def test_extract_list_response(self):
        content = [
            {"type": "text", "text": "Hello AEGIS"}
        ]
        result = extract_response_text(content)
        self.assertEqual(result, "Hello AEGIS")

    @patch("evaluator.create_llm")
    def test_successful_evaluation(self, mock_create):
        mock_llm = MagicMock()
        mock_llm.invoke.return_value.content = [
            {
                "type": "text",
                "text": (
                    '{"accuracy": 4, "clarity": 3, '
                    '"relevance": 3, "feedback": "Good response."}'
                )
            }
        ]
        mock_create.return_value = mock_llm

        result = evaluate_response(
            "A clear sample response.",
            ["Simple", "Accurate"]
        )

        self.assertEqual(result["total"], 10)
        self.assertEqual(result["accuracy"], 4)

    @patch("evaluator.create_llm")
    def test_invalid_scores_are_rejected(self, mock_create):
        mock_llm = MagicMock()
        mock_llm.invoke.return_value.content = (
            '{"accuracy": 9, "clarity": 3, '
            '"relevance": 3, "feedback": "Invalid score"}'
        )
        mock_create.return_value = mock_llm

        with self.assertRaises(RuntimeError):
            evaluate_response("Sample", ["Accurate"])


if __name__ == "__main__":
    unittest.main()
