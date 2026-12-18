def evaluate_response(question: str, response: str) -> dict:
    """Calculate basic response-quality indicators."""

    words = response.split()

    question_words = {
        word.lower().strip(".,?!:")
        for word in question.split()
        if len(word) > 3
    }

    response_words = {
        word.lower().strip(".,?!:")
        for word in response.split()
    }

    matched_words = question_words.intersection(response_words)

    coverage = (
        len(matched_words) / len(question_words)
        if question_words else 0
    )

    return {
        "word_count": len(words),
        "non_empty": bool(response.strip()),
        "keyword_coverage": round(coverage, 2)
    }