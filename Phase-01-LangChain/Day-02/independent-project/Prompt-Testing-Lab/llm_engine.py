import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def create_llm():

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0.3
    )


def execute_prompt(prompt_template, user_input):

    llm = create_llm()

    messages = prompt_template.invoke({
        "user_input": user_input
    })

    response = llm.invoke(messages)

    return response.content