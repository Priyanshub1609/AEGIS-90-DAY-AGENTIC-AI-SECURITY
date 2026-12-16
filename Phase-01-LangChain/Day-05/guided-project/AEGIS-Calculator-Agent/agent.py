from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from calculator_tools import(
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers
)

from config import GOOGLE_API_KEY, MODEL_NAME, validate_config

def create_calculator_agent():
    validate_config()

    model =  ChatGoogleGenerativeAI(
        model = MODEL_NAME,
        google_api_key = GOOGLE_API_KEY
    )

    tools = [
        add_numbers,
        subtract_numbers,
        multiply_numbers,
        divide_numbers
    ]

    agent = create_agent(
        model = model,
        tools = tools,
        system_prompt=(
            "You are a AEGIS Calculator Agent."
            "Use the available calculator tools for mathematical calculations."
            "Never invent calculations results."
            "Explain the final answer clearly."
            "If division by zero occurs, explain the error."
        )
    )

    return agent


def ask_calculator(question: str):

    agent = create_calculator_agent()

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    messages = response["messages"]

    # Display which tools were requested
    for message in messages:
        for call in getattr(message, "tool_calls", []):
            print(f"[AEGIS Tool Selected: {call['name']}]")

        # Confirm actual tool execution
        if getattr(message, "type", None) == "tool":
            print(f"[Tool Executed: {message.name}]")

    content = messages[-1].content

    # Handle Gemini's structured content blocks
    if isinstance(content, list):
        return "\n".join(
            block["text"]
            for block in content
            if isinstance(block, dict)
            and block.get("type") == "text"
            and "text" in block
        )

    return content
