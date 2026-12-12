
import json

from llm_engine import create_llm


def extract_response_text(content):
    """
    Extract text from Gemini's response.
    Supports both string and list-based content.
    """

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict):
                if (
                    block.get("type") == "text"
                    and isinstance(block.get("text"), str)
                ):
                    text_parts.append(block["text"])

        if text_parts:
            return "\n".join(text_parts).strip()

    raise RuntimeError("Unexpected Gemini response format.")


def evaluate_response(response, expected_characteristics):

    llm = create_llm()

    evaluation_prompt = f"""
You are an expert AI response evaluator.

Evaluate the AI response against the expected characteristics.

Expected characteristics:
{expected_characteristics}

AI response:
{response}

Use this scoring system:

Accuracy: 0 to 4
Clarity: 0 to 3
Relevance: 0 to 3

Scoring rules:
- Accuracy measures factual correctness.
- Clarity measures readability and explanation quality.
- Relevance measures how well the response addresses the task.

Return ONLY one valid JSON object.

Required format:
{{
    "accuracy": 4,
    "clarity": 3,
    "relevance": 3,
    "feedback": "Explain the evaluation briefly."
}}

Do not use Markdown code fences.
Do not add text outside the JSON object.
"""

    try:
        result = llm.invoke(evaluation_prompt)

        # Extract actual text from Gemini response.
        raw_content = extract_response_text(result.content)

        # Locate JSON object.
        start = raw_content.find("{")

        if start == -1:
            raise ValueError("No JSON object found.")

        evaluation, _ = json.JSONDecoder().raw_decode(
            raw_content[start:]
        )

        if not isinstance(evaluation, dict):
            raise ValueError("Evaluation must be a JSON object.")

        # Extract scores.
        accuracy = evaluation["accuracy"]
        clarity = evaluation["clarity"]
        relevance = evaluation["relevance"]
        feedback = evaluation["feedback"]

        # Validate score ranges.
        if type(accuracy) is not int or not 0 <= accuracy <= 4:
            raise ValueError("Accuracy must be between 0 and 4.")

        if type(clarity) is not int or not 0 <= clarity <= 3:
            raise ValueError("Clarity must be between 0 and 3.")

        if type(relevance) is not int or not 0 <= relevance <= 3:
            raise ValueError("Relevance must be between 0 and 3.")

        if not isinstance(feedback, str):
            raise ValueError("Feedback must be a string.")

        total = accuracy + clarity + relevance

        return {
            "accuracy": accuracy,
            "clarity": clarity,
            "relevance": relevance,
            "total": total,
            "feedback": feedback
        }

    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:

        raise RuntimeError(
            f"Invalid Gemini evaluation output: {error}"
        ) from error

    except Exception as error:

        raise RuntimeError(
            f"Evaluation failed: {error}"
        ) from error
