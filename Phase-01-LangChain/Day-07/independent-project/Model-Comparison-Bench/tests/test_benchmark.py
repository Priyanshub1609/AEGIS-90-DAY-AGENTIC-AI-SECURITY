
import json
import csv
import sys

from config import (
    BENCHMARK_MODELS,
    BENCHMARK_QUESTIONS,
    REPORTS_DIR
)

from benchmark import run_benchmark
from evaluator import evaluate_response


def generate_summary(all_results):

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

        total = len(model_results)
        success_count = len(successful)

        latencies = [
            r["latency_seconds"]
            for r in model_results
        ]

        evaluated = [
            r for r in successful
            if r.get("evaluation") is not None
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
                    for r in evaluated
                ) / len(evaluated), 2
            ) if evaluated else 0,

            "average_keyword_coverage": round(
                sum(
                    r["evaluation"]["keyword_coverage"]
                    for r in evaluated
                ) / len(evaluated), 2
            ) if evaluated else 0
        }

    return summary


def save_summary(summary):

    summary_path = REPORTS_DIR / "benchmark_summary.json"

    with open(summary_path, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4, ensure_ascii=False)

    print(f"Summary report updated: {summary_path}")


def refresh_summary():

    json_path = REPORTS_DIR / "benchmark_results.json"

    if not json_path.exists():
        print("Error: benchmark_results.json not found.")
        return

    with open(json_path, "r", encoding="utf-8") as file:
        all_results = json.load(file)

    for result in all_results:

        if result["status"] == "success":
            result["evaluation"] = evaluate_response(
                result["question"],
                result["response"]
            )
        else:
            result["evaluation"] = None

    summary = generate_summary(all_results)
    save_summary(summary)

    print("\n=== REFRESHED MODEL SUMMARY ===")

    for model, metrics in summary.items():
        print(f"\nModel: {model}")
        for metric, value in metrics.items():
            print(f"{metric}: {value}")


def save_reports(all_results):

    json_path = REPORTS_DIR / "benchmark_results.json"

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(all_results, file, indent=4, ensure_ascii=False)

    csv_path = REPORTS_DIR / "benchmark_results.csv"

    fieldnames = [
        "model",
        "question",
        "trial",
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

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for result in all_results:
            evaluation = result.get("evaluation") or {}

            writer.writerow({
                "model": result["model"],
                "question": result["question"],
                "trial": result["trial"],
                "latency_seconds": result["latency_seconds"],
                "status": result["status"],
                "word_count": evaluation.get("word_count", 0),
                "keyword_coverage": evaluation.get(
                    "keyword_coverage", 0
                ),
                "error": result["error"]
            })

    print(f"JSON report: {json_path}")
    print(f"CSV report: {csv_path}")


def main():

    all_results = []

    print("\n=== MODEL COMPARISON BENCH ===")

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
                f"Trial: {result['trial']} | "
                f"Status: {result['status']} | "
                f"Latency: {result['latency_seconds']} seconds"
            )

    summary = generate_summary(all_results)

    save_reports(all_results)
    save_summary(summary)

    print("\nBenchmark completed successfully.")


if __name__ == "__main__":

    if "--refresh-summary" in sys.argv:
        refresh_summary()
    else:
        main()
