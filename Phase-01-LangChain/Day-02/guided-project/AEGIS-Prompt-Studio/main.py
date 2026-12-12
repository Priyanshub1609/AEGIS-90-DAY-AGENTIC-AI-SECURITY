
from prompt_manager import (
    create_teaching_prompt,
    validate_prompt_inputs
)
from llm_engine import generate_response


def main():
    print("=" * 45)
    print("       AEGIS PROMPT STUDIO")
    print("=" * 45)
    print("Enter 'exit' as the topic to quit.")

    while True:
        topic = input("\nEnter topic: ").strip()

        if topic.lower() == "exit":
            print("AEGIS shutting down. Goodbye!")
            break

        difficulty = input("Enter difficulty: ").strip()
        language = input("Enter language: ").strip()

        try:
            validate_prompt_inputs(
                topic,
                difficulty,
                language
            )

            prompt = create_teaching_prompt()

            messages = prompt.invoke({
                "topic": topic,
                "difficulty": difficulty,
                "language": language
            })

            print("\nAEGIS is thinking...\n")

            answer = generate_response(messages)

            print("-" * 45)
            print("AEGIS RESPONSE:")
            print("-" * 45)
            print(answer)
            print("-" * 45)

        except (ValueError, RuntimeError) as error:
            print(f"\nAEGIS ERROR: {error}")


if __name__ == "__main__":
    main()
