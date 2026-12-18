
import time

from model_runner import create_model
from config import BENCHMARK_REPEATS


def run_benchmark(model_key: str, questions: list):

    model = create_model(model_key)
    results = []

    for question in questions:

        for trial in range(1, BENCHMARK_REPEATS + 1):

            start_time = time.perf_counter()

            try:
                response = model.invoke(question)

                latency = time.perf_counter() - start_time

                content = response.content

                if isinstance(content, list):
                    content = "\n".join(
                        block.get("text", "")
                        for block in content
                        if isinstance(block, dict)
                        and block.get("type") == "text"
                    )

                results.append({
                    "model": model_key,
                    "question": question,
                    "trial": trial,
                    "response": str(content),
                    "latency_seconds": round(latency, 3),
                    "status": "success",
                    "error": None
                })

            except Exception as error:

                latency = time.perf_counter() - start_time

                results.append({
                    "model": model_key,
                    "question": question,
                    "trial": trial,
                    "response": "",
                    "latency_seconds": round(latency, 3),
                    "status": "failed",
                    "error": str(error)
                })

    return results
