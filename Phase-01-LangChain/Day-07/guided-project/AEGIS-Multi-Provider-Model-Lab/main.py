from model_factory import create_model
from config import DEFAULT_PROVIDER


def run_agent():
    print("\n=== AEGIS Multi-Provider Model Lab ===")

    print("Available providers:")
    print("1. Gemini")
    print("2. Ollama")

    choice = input("\nSelect provider (1/2): ").strip()

    providers = {
        "1": "gemini",
        "2": "ollama"
    }

    provider = providers.get(choice, DEFAULT_PROVIDER if not choice else None)

    if provider is None:
        print("Invalid provider selection.")
        return

    try:
        model = create_model(provider)

        question = input("\nEnter your question: ")

        response = model.invoke(question)

        print("\nAEGIS Response:")
        content = response.content

        if isinstance(content,str):
            print(content)

        elif isinstance(content, list):
            for block in content:
                if isinstance(block, dict) and block.get("type") == "text":
                    print(block.get("text",""))

                else:
                    print(str(content))

    except Exception as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    run_agent()