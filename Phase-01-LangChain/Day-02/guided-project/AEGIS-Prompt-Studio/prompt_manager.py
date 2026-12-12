from langchain_core.prompts import ChatPromptTemplate


def create_teaching_prompt():
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are AEGIS, an expert AI teacher.

            Teaching rules:
            - Explain concepts in simple English.
            - Teach one concept at a time.
            - Include real-world examples.
            - Avoid unnecessary technical jargon.
            """
        ),
        (
            "human",
            """
            Topic: {topic}
            Difficulty: {difficulty}
            Language: {language}

            Explain this topic with a practical example.
            """
        )
    ])

    return prompt


from langchain_core.prompts import ChatPromptTemplate


def create_teaching_prompt():
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are AEGIS, an expert AI teacher.

            Teaching rules:
            - Explain concepts in simple English.
            - Teach one concept at a time.
            - Include real-world examples.
            - Avoid unnecessary technical jargon.
            """
        ),
        (
            "human",
            """
            Topic: {topic}
            Difficulty: {difficulty}
            Language: {language}

            Explain this topic with a practical example.
            """
        )
    ])

    return prompt


def validate_prompt_inputs(topic, difficulty, language):
    if not topic or not topic.strip():
        raise ValueError("Topic cannot be empty.")

    if not difficulty or not difficulty.strip():
        raise ValueError("Difficulty cannot be empty.")

    if not language or not language.strip():
        raise ValueError("Language cannot be empty.")

    return True
