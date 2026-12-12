from datetime import datetime


def generate_report(results):

    filename = "prompt_testing_report.txt"

    total_scores = {}

    for result in results:
        prompt_name = result["prompt_name"]
        score = result["evaluation"]["total"]

        if prompt_name not in total_scores:
            total_scores[prompt_name] = []

        total_scores[prompt_name].append(score)

    with open(filename, "w", encoding="utf-8") as file:

        file.write("=" * 55 + "\n")
        file.write("       PROMPT TESTING LAB REPORT\n")
        file.write("=" * 55 + "\n")

        file.write(
            f"Generated: {datetime.now()}\n\n"
        )

        file.write("PROMPT PERFORMANCE\n")
        file.write("-" * 55 + "\n")

        for prompt_name, scores in total_scores.items():

            average = sum(scores) / len(scores)

            file.write(f"\nPrompt: {prompt_name}\n")
            file.write(f"Average Score: {average:.2f}/10\n")

        file.write("\nDETAILED RESULTS\n")
        file.write("-" * 55 + "\n")

        for result in results:

            evaluation = result["evaluation"]

            file.write(f"\nTest ID: {result['test_id']}\n")
            file.write(f"Prompt: {result['prompt_name']}\n")
            file.write(f"Score: {evaluation['total']}/10\n")
            file.write(f"Feedback: {evaluation['feedback']}\n")

        file.write("\n" + "=" * 55 + "\n")
        file.write("END OF REPORT\n")

    return filename