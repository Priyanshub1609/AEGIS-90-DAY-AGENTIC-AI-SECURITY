from langchain_core.prompts import ChatPromptTemplate


def create_prompt_templates():

    basic_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a helpful AI assistant."
        ),
        (
            "human",
            "{user_input}"
        )
    ])

    structured_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an expert AI assistant.

            Follow these instructions:
            1. Understand the user's task carefully.
            2. Provide accurate information.
            3. Use simple and clear English.
            4. Include practical examples when useful.
            5. Avoid unnecessary information.
            6. Follow the requested output format.
            """
        ),
        (
            "human",
            """
            Task:
            {user_input}

            Provide a clear, accurate and well-structured response.
            """
        )
    ])

    return {
        "Basic Prompt": basic_prompt,
        "Structured Prompt": structured_prompt
    }


def format_prompt(prompt_template, user_input):

    return prompt_template.invoke({
        "user_input": user_input
    })