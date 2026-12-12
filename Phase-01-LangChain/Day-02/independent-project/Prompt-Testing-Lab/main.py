from test_cases import TEST_CASES
from prompt_manager import create_prompt_templates
from llm_engine import execute_prompt
from evaluator import evaluate_response
from report_generator import generate_report


def main():

    print("=" * 60)
    print("             PROMPT TESTING LAB")
    print("=" * 60)

    prompts = create_prompt_templates()

    results = []

    for test_case in TEST_CASES:

        print(f"\nTesting: {test_case['name']}")

        for prompt_name, prompt_template in prompts.items():

            print(f"\nRunning {prompt_name}...")

            try:
                # Generate AI response
                response = execute_prompt(
                    prompt_template,
                    test_case["input"]
                )

                print("Response generated successfully.")

                # Evaluate AI response
                evaluation = evaluate_response(
                    response,
                    test_case["expected_characteristics"]
                )

                print(
                    f"Score: {evaluation['total']}/10"
                )

                # Store results
                results.append({
                    "test_id": test_case["id"],
                    "prompt_name": prompt_name,
                    "response": response,
                    "evaluation": evaluation
                })

            except Exception as error:

                print(
                    f"Error during {prompt_name}: {error}"
                )

    if results:

        report_file = generate_report(results)

        print("\n" + "=" * 60)
        print("TESTING COMPLETED")
        print("=" * 60)

        print(f"Successful evaluations: {len(results)}")
        print(f"Report generated: {report_file}")

    else:

        print("\nNo successful evaluations were recorded.")


if __name__ == "__main__":
    main()