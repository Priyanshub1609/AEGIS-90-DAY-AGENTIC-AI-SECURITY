from agent import ask_support

def main():
    print("\n====================================")
    print("              FAQ SUPPORT AGENT")
    print("====================================")
    print("Ask your questions.")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("Customer: ").strip()

        if question.lower() == "exit":
            print("Support: Thank you for contacting us. Goodbye!")
            break

        if not question:
            print("Support: Please enter a question.\n")
            continue

        try:
            result = ask_support(question)
            messages = result.get("messages",[])
            content = messages[-1].content 

            print("\nSupport:")

            if isinstance(content, list):
                for block in content:
                    if isinstance(block,dict) and block.get("type") == "text":
                        print(block.get("text",""))

            else:
                print(content)

        except Exception as error:
            print(f"Support: Something went wrong: {error}\n")


if __name__=="__main__":
    main()
