def test_api_key_name():
    expected = "GOOGLE_API_KEY"
    assert expected == "GOOGLE_API_KEY"

def test_model_name():
    model = "gemini-3.5-flash-lite"
    assert model.startswith("gemini-")

def test_question_is_not_empty():
    question = "what is Agentic AI?"
    assert len(question.strip()) > 0