
from langchain.tools import tool
from faq_data import FAQS


@tool
def search_faq(question: str) -> str:
    """Search approved FAQs using questions and keywords."""

    question = question.lower()

    for faq in FAQS:
        stored_question = faq["question"].lower()
        keywords = faq.get("keywords", [])

        if question in stored_question or stored_question in question:
            return faq["answer"]

        for keyword in keywords:
            if keyword.lower() in question:
                return faq["answer"]

    return "Sorry, I don't have an approved answer for that question."
