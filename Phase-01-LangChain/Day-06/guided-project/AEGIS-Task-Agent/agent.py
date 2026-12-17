from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from config import GOOGLE_API_KEY, MODEL_NAME

from task_tools import(
    create_task_plan,
    calculate_task_cost,
    delete_file
)

from middleware import safety_middleware

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model = MODEL_NAME,
    google_api_key = GOOGLE_API_KEY
)

# Register available tools
tools = [
    create_task_plan,
    calculate_task_cost,
    delete_file
]

# Create AEGIS Task Agent
agent = create_agent(
    model=llm,
    tools=tools,
    middleware=[safety_middleware],
    system_prompt="""
    You are AEGIS Task Agent.

    Your responsibilities:
    1. Understand user tasks.
    2. Create step-by-step execution plans.
    3. Calculate task costs when requested.
    4. Use available tools when appropriate.
    5. Report results clearly.

    SECURITY RULES:
    - Never claim an action succeeded without verification.
    - Never bypass middleware restrictions.
    - Never attempt to execute restricted actions again
      after middleware blocks them.
    - Explain security blocks honestly.
    """
)

def run_task(task: str):
    """Execute a user task trough AEGIS agent."""

    return agent.invoke({
        "messages": [
            {"role": "user","content":task}
        ]
    })