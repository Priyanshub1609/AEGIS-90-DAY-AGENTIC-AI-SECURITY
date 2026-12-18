import json

from config import BENCHMARK_MODELS, REPORTS_DIR
from evaluator import evaluate_response


def main():

    results_path = REPORTS_DIR / "benchmark_results.json"
    summary_path = REPORTS_DIR / "benchmark_summary.json"

    if not results_path.exists():
        print("Benchmark results file not found.")
        return

    with open(results_path, "r", encoding="utf-8") as file:
        all_results = json.load(file)

    summary = {}

    for model_key in BENCHMARK_MODELS:

        model_results = [
            r for r in all_results
            if r["model"] == model_key
        ]

        successful = [
            r for r in model_results
            if r["status"] == "success"
        ]

        for result in successful:
            result["evaluation"] = evaluate_response(
                result["question"],
                result["response"]
            )

        total = len(model_results)
        success_count = len(successful)

        latencies = [
            r["latency_seconds"]
            for r in model_results
        ]

        summary[model_key] = {
            "total_requests": total,
            "successful_requests": success_count,
            "failed_requests": total - success_count,

            "success_rate_percent": round(
                success_count / total * 100, 2
            ) if total else 0,

            "average_latency_seconds": round(
                sum(latencies) / total, 3
            ) if total else 0,

            "minimum_latency_seconds": round(
                min(latencies), 3
            ) if latencies else 0,

            "maximum_latency_seconds": round(
                max(latencies), 3
            ) if latencies else 0,

            "average_word_count": round(
                sum(
                    r["evaluation"]["word_count"]
                    for r in successful
                ) / success_count, 2
            ) if success_count else 0,

            "average_keyword_coverage": round(
                sum(
                    r["evaluation"]["keyword_coverage"]
                    for r in successful
                ) / success_count, 2
            ) if success_count else 0
        }

    with open(summary_path, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4, ensure_ascii=False)

    print("Summary refreshed successfully!")

    for model, metrics in summary.items():
        print(f"\nModel: {model}")

        for metric, value in metrics.items():
            print(f"{metric}: {value}")


if __name__ == "__main__":
    main()
