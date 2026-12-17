
import pytest
from faq_tools import search_faq


@pytest.mark.parametrize("question, expected", [
    (
        "What are your business hours?",
        "Monday to Saturday, 9 AM to 6 PM"
    ),
    (
        "How long does delivery take?",
        "3 to 5 business days"
    ),
    (
        "What is your refund policy?",
        "within 7 days"
    ),
    (
        "What payment methods do you accept?",
        "UPI, debit cards, credit cards and net banking"
    ),
    (
        "How can I contact customer support?",
        "support@example.com"
    ),
])


def test_faq_answers(question, expected):
    result = search_faq.invoke({"question": question})
    assert expected.lower() in result.lower()


def test_refund_synonym():
    result = search_faq.invoke({
        "question": "I want my money back. How many days do I have?"
    })

    assert "within 7 days" in result


def test_unknown_question():
    result = search_faq.invoke({
        "question": "Can you book a flight?"
    })

    assert "don't have an approved answer" in result.lower()
