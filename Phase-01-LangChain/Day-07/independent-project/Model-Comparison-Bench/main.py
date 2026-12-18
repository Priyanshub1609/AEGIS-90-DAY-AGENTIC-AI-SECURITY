
import json
import csv

from config import (
    BENCHMARK_MODELS,
    BENCHMARK_QUESTIONS,
    REPORTS_DIR
)
from benchmark import run_benchmark
from evaluator import evaluate_response


def main():

    all_results = []

    print("\n=== MODEL COMPARISON BENCH ===")

    # Run benchmarks for every configured model
    for model_key in BENCHMARK_MODELS:

        print(f"\nTesting model: {model_key}")

        results = run_benchmark(
            model_key,
            BENCHMARK_QUESTIONS
        )

        for result in results:

            if result["status"] == "success":
                result["evaluation"] = evaluate_response(
                    result["question"],
                    result["response"]
                )
            else:
                result["evaluation"] = None

            all_results.append(result)

            print(
                f"Status: {result['status']} | "
                f"Latency: {result['latency_seconds']} seconds"
            )

    # Generate aggregate model statistics
    summary = {}

    for model_key in BENCHMARK_MODELS:

        model_results = [
            result for result in all_results
            if result["model"] == model_key
        ]

        successful = [
            result for result in model_results
            if result["status"] == "success"
        ]

        total = len(model_results)
        success_count = len(successful)

        summary[model_key] = {
            "total_requests": total,

            "successful_requests": success_count,

            "success_rate_percent": round(
                (success_count / total) * 100, 2
            ) if total else 0,

            "average_latency_seconds": round(
                sum(r["latency_seconds"] for r in model_results) / total,
                3
            ) if total else 0,

            "average_word_count": round(
                sum(
                    r["evaluation"]["word_count"]
                    for r in successful
                ) / success_count,
                2
            ) if success_count else 0,

            "average_keyword_coverage": round(
                sum(
                    r["evaluation"]["keyword_coverage"]
                    for r in successful
                ) / success_count,
                2
            ) if success_count else 0
        }

    # Save detailed JSON report
    json_path = REPORTS_DIR / "benchmark_results.json"

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(
            all_results,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Save CSV report
    csv_path = REPORTS_DIR / "benchmark_results.csv"

    fieldnames = [
        "model",
        "question",
        "latency_seconds",
        "status",
        "word_count",
        "keyword_coverage",
        "error"
    ]

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for result in all_results:

            evaluation = result["evaluation"] or {}

            writer.writerow({
                "model": result["model"],
                "question": result["question"],
                "latency_seconds": result["latency_seconds"],
                "status": result["status"],
                "word_count": evaluation.get("word_count", 0),
                "keyword_coverage": evaluation.get(
                    "keyword_coverage", 0
                ),
                "error": result["error"]
            })

    # Save aggregate summary
    summary_path = REPORTS_DIR / "benchmark_summary.json"

    with open(summary_path, "w", encoding="utf-8") as file:
        json.dump(
            summary,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Display comparison summary
    print("\n=== MODEL COMPARISON SUMMARY ===")

    for model, metrics in summary.items():

        print(f"\nModel: {model}")
        print(f"Total requests: {metrics['total_requests']}")
        print(f"Successful requests: {metrics['successful_requests']}")
        print(f"Success rate: {metrics['success_rate_percent']}%")
        print(
            f"Average latency: "
            f"{metrics['average_latency_seconds']} seconds"
        )
        print(f"Average word count: {metrics['average_word_count']}")
        print(
            f"Average keyword coverage: "
            f"{metrics['average_keyword_coverage']}"
        )

    print("\nBenchmark completed successfully.")
    print(f"JSON report: {json_path}")
    print(f"CSV report: {csv_path}")
    print(f"Summary report: {summary_path}")


if __name__ == "__main__":
    main()