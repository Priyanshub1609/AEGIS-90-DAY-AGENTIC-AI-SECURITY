
from agent import ask_assistant


def main():
    print("\n===================================")
    print("       UTILITY AI ASSISTANT")
    print("===================================")
    print("I can help with:")
    print("1. Calculations")
    print("2. Unit conversions")
    print("3. Currency conversions")
    print("4. Weather information")
    print("\nType 'exit' to close the assistant.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Assistant: Goodbye!")
            break

        if not question:
            print("Assistant: Please enter a question.")
            continue

        try:
            print("\nAssistant: Thinking...")
            answer = ask_assistant(question)
            print(f"\nAssistant: {answer}")

        except Exception as error:
            print(f"\nAssistant: Something went wrong: {error}")


if __name__ == "__main__":
    main()
