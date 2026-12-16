from agent import ask_calculator

def main():
    print("=================================")
    print("     AEGIS CALCULATOR AGENT")
    print("==================================")
    print("Ask me any mathematical question.")
    print("Type 'exit' to stop.")


    while True:

        question = input("\nYou: ").strip()
        if question.lower()=="exit":
            print("\nAEGIS: Goodbye, Sir!")
            break

        if not question:
            print("AEGIS: Please enter a question.")
            continue

        try:
            print("\nAEGIS is calculating.....")

            answer = ask_calculator(question)

            print(f"\nAEGIS: {answer}")

        except Exception as error:
            print(f"\nAEGIS Error: {error}")


if __name__=="__main__":
    main()