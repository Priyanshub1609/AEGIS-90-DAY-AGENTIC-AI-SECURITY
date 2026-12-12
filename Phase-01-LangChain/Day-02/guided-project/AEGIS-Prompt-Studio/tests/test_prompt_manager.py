
import unittest

from prompt_manager import (
    create_teaching_prompt,
    validate_prompt_inputs
)


class TestPromptManager(unittest.TestCase):

    def test_valid_inputs(self):
        result = validate_prompt_inputs(
            "Cybersecurity",
            "Beginner",
            "English"
        )
        self.assertTrue(result)

    def test_empty_topic(self):
        with self.assertRaises(ValueError):
            validate_prompt_inputs(
                "",
                "Beginner",
                "English"
            )

    def test_empty_difficulty(self):
        with self.assertRaises(ValueError):
            validate_prompt_inputs(
                "Python",
                "",
                "English"
            )

    def test_empty_language(self):
        with self.assertRaises(ValueError):
            validate_prompt_inputs(
                "Python",
                "Beginner",
                ""
            )

    def test_whitespace_topic(self):
        with self.assertRaises(ValueError):
            validate_prompt_inputs(
                "   ",
                "Beginner",
                "English"
            )

    def test_prompt_creation(self):
        prompt = create_teaching_prompt()

        messages = prompt.invoke({
            "topic": "Cybersecurity",
            "difficulty": "Beginner",
            "language": "English"
        })

        self.assertEqual(len(messages.messages), 2)
        self.assertIn(
            "Cybersecurity",
            messages.messages[1].content
        )


if __name__ == "__main__":
    unittest.main()
