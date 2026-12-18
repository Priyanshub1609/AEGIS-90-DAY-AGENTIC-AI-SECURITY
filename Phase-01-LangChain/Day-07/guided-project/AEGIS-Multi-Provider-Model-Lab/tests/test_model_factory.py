import pytest
from unittest.mock import patch, MagicMock

import model_factory


def test_create_gemini_model():
    with patch.object(
        model_factory,
        "GOOGLE_API_KEY",
        "fake-test-key"
    ):
        with patch.object(
            model_factory,
            "ChatGoogleGenerativeAI"
        ) as mock_gemini:

            model_factory.create_model("gemini")

            mock_gemini.assert_called_once()


def test_create_ollama_model():
    with patch.object(
        model_factory,
        "ChatOllama"
    ) as mock_ollama:

        model_factory.create_model("ollama")

        mock_ollama.assert_called_once()


def test_unsupported_provider():
    with pytest.raises(ValueError):
        model_factory.create_model("unknown")


def test_missing_google_api_key():
    with patch.object(
        model_factory,
        "GOOGLE_API_KEY",
        None
    ):
        with pytest.raises(ValueError):
            model_factory.create_model("gemini")