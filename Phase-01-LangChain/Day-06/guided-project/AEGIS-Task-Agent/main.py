from agent import run_task


def main():
    print("\n================================")
    print("       AEGIS TASK AGENT")
    print("================================")
    print("Type 'exit' to quit.\n")

    while True:
        task = input("You: ").strip()

        if task.lower() == "exit":
            print("AEGIS: Session terminated. Goodbye!")
            break

        if not task:
            print("AEGIS: Please enter a task.")
            continue

        try:
            result = run_task(task)

            print("\nAEGIS:")

            messages = result.get("messages", [])
            if messages:
                content = messages[-1].content

                if isinstance(content, list):
                    for block in content:
                        if isinstance(block, dict):
                            if block.get("type") == "text":
                                print(block.get("text", ""))
                        else:
                            print(block)
                else:
                    print(content)

            print()

        except Exception as error:
            print(f"AEGIS Error: {error}")


if __name__ == "__main__":
    main()