
from unittest.mock import MagicMock, patch

import research_engine


def test_research_answer_returns_text():

    mock_response = MagicMock()
    mock_response.text = "Agentic AI is an AI system that can take actions."

    with patch.object(
        research_engine,
        "llm",
        MagicMock()
    ) as mock_llm:

        mock_llm.invoke.return_value = mock_response

        result = research_engine.get_research_answer(
            "What is Agentic AI?"
        )

    assert result == "Agentic AI is an AI system that can take actions."
    mock_llm.invoke.assert_called_once()


def test_research_answer_sends_question():

    mock_response = MagicMock()
    mock_response.text = "Research answer."

    with patch.object(
        research_engine,
        "llm",
        MagicMock()
    ) as mock_llm:

        mock_llm.invoke.return_value = mock_response

        research_engine.get_research_answer(
            "Explain LangChain"
        )

        prompt_sent = mock_llm.invoke.call_args[0][0]

    assert "Explain LangChain" in prompt_sent
    assert "Short Answer" in prompt_sent


def test_research_answer_handles_api_error():

    with patch.object(
        research_engine,
        "llm",
        MagicMock()
    ) as mock_llm:

        mock_llm.invoke.side_effect = Exception("API unavailable")

        try:
            research_engine.get_research_answer("What is AI?")
            assert False, "Expected API error was not raised"

        except Exception as error:
            assert str(error) == "API unavailable"
