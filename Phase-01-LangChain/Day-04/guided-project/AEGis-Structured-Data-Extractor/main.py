
from llm_engine import extract_candidate_profile


def main():
    print("\n====================================")
    print("   AEGIS STRUCTURED DATA EXTRACTOR")
    print("====================================")

    print("\nEnter candidate information:")
    text = input("> ")

    if not text.strip():
        print("Error: Input cannot be empty.")
        return

    try:
        print("\nExtracting candidate information...")

        profile = extract_candidate_profile(text)

        print("\n========== EXTRACTED PROFILE ==========")
        print(profile.model_dump_json(indent=2))
        print("=======================================")

    except Exception as error:
        print(f"\nExtraction failed: {error}")


if __name__ == "__main__":
    main()
