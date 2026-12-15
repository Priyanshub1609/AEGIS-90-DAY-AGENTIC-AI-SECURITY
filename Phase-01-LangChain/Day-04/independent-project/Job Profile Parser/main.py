
from parser import parse_candidate_profile


def main():
    print("\n====================================")
    print("   AEGIS JOB PROFILE PARSER")
    print("====================================")

    print("\nEnter candidate information:")
    prompt = input("> ")

    if not prompt.strip():
        print("Error: Input cannot be empty.")
        return

    try:
        print("\nExtracting candidate information...")

        profile = parse_candidate_profile(prompt)

        print("\n========== EXTRACTED PROFILE ==========")
        print(profile.model_dump_json(indent=2))
        print("=======================================")

    except Exception as error:
        print(f"\nExtraction failed: {error}")


if __name__ == "__main__":
    main()
