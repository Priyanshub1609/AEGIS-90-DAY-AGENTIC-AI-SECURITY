from research_engine import get_research_answer


def main():

    print("=" * 55)
    print("          AEGIS RESEARCH Q&A ASSISTANT")
    print("=" * 55)

    print("\nWelcome to AEGIS!")
    print("Ask your research questions.")
    print("Type 'exit' to close the assistant.")

    while True:

        question = input("\nAsk your research question: ").strip()

        # Exit condition
        if question.lower() == "exit":
            print("\nAEGIS: Goodbye! Have a productive day.")
            break

        # Empty input validation
        if not question:
            print("\nWarning: Please enter a valid question.")
            continue

        try:

            print("\nAEGIS is researching...")

            answer = get_research_answer(question)

            print("\n" + "=" * 55)
            print("                 RESEARCH REPORT")
            print("=" * 55)

            print(answer)

            print("\n" + "=" * 55)

        except Exception as error:

            print("\nAEGIS encountered an error.")
            print("Please check your connection or API configuration.")
            print("Technical details:", error)


if __name__ == "__main__":
    main()