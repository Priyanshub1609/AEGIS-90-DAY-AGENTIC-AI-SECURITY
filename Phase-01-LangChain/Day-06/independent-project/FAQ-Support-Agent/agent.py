from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from config import GOOGLE_API_KEY, MODEL_NAME
from faq_tools import search_faq

llm = ChatGoogleGenerativeAI(
    model = MODEL_NAME,
    google_api_key = GOOGLE_API_KEY
)

agent = create_agent(
    model=llm,
    tools=[search_faq],
    system_prompt="""
    You are a professional customer support assistant.
    
    RULES:
    1. Answer customer questions using the FAQ tool.
    2. Never invent company policies.
    3. If the FAQ tool has no approved answer,
       clearly say that you do not have that information.
    4. Be polite, clear and helpful.
    5. Never claim an action was completed unless verified.
    6. Never claim that you can process refunds, modify orders,
       issue payments, ir perform actions unless an authorized
       tool actually supports that action.
    """
)


def ask_support(question: str):
    return agent.invoke({
        "messages": [
            {"role":"user","content":question}
        ]
    })