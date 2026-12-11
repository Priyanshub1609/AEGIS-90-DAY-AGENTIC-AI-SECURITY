import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from prompts import RESEARCH_PROMPT


load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key
)

def get_research_answer(question):
    full_prompt = f"""
    {RESEARCH_PROMPT}

    Research Question:
    {question}
    """
    response = llm.invoke(full_prompt)
    return response.text