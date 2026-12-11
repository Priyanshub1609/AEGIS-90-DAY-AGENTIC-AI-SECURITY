import os

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")


llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key
)

question = input("Ask AEGIS: ")

try:

    response =  llm.invoke(question)

    print("AEGIS Response:")
    print(response.text)

except Exception as error:
    print("\nAEGIS encountered an error.")
    print("Please check your internet connection and API configuration.")
    print("Technical details:",error)