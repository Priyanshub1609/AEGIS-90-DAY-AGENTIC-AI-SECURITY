
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from config import MODEL_NAME, GOOGLE_API_KEY

from utility_tools import (
    calculate,
    convert_units,
    convert_currency,
    get_weather
)


# Register all four tools
tools = [
    calculate,
    convert_units,
    convert_currency,
    get_weather
]


# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=GOOGLE_API_KEY
)


# Create the Utility Assistant agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a helpful Utility Assistant.

    You can:
    1. Perform mathematical calculations.
    2. Convert measurement units.
    3. Convert currencies using exchange-rate data.
    4. Retrieve current weather information.

    IMPORTANT RULES:
    - Always use the appropriate tool for calculations.
    - Never invent exchange rates.
    - Never invent weather information.
    - Use the weather tool for weather questions.
    - Explain results clearly and simply.
    - If a tool returns an error, communicate it honestly.
    """
)


def ask_assistant(question: str) -> str:
    """Send a question to the Utility Assistant."""

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    content = response["messages"][-1].content

    if isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                text_parts.append(block.get("text", ""))

        return "\n".join(text_parts)

    return str(content)