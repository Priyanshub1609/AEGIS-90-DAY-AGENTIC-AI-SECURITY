
# Model Comparison Bench

A Python-based benchmarking tool that compares multiple AI models using repeated trials, response latency, execution success rate, response length, and basic keyword coverage.

## Project Overview

Model Comparison Bench evaluates three language models:

- **Gemini:** gemini-3.5-flash-lite
- **Llama:** llama3.2:3b (Ollama)
- **Qwen:** qwen2.5:3b (Ollama)

Each model receives the same benchmark questions, with three repeated trials per question.

The project generates JSON and CSV reports for performance analysis.

## Features

- Multi-model benchmarking
- Gemini API integration
- Local model integration through Ollama
- Repeated benchmark trials
- Response latency measurement
- Success and failure tracking
- Minimum, maximum, and average latency
- Basic response evaluation
- Automatic JSON and CSV report generation
- Automated tests using pytest

## Project Structure

```text
Model-Comparison-Bench/
│
├── main.py
├── config.py
├── model_runner.py
├── benchmark.py
├── evaluator.py
├── refresh_summary.py
├── README.md
│
├── reports/
│   ├── benchmark_results.json
│   ├── benchmark_results.csv
│   └── benchmark_summary.json
│
└── tests/
    └── test_benchmark.py
```

## Technologies Used

- Python
- LangChain Google GenAI
- LangChain Ollama
- Ollama
- Gemini API
- Pytest
- JSON
- CSV

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project

```bash
cd Model-Comparison-Bench
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### 5. Install dependencies

Install the required packages:

```bash
pip install langchain langchain-google-genai langchain-ollama python-dotenv pytest
```

## Configuration

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Never publish your real API key.

For local models, install Ollama and download the required models:

```bash
ollama pull llama3.2:3b
ollama pull qwen2.5:3b
```

Ensure the Ollama service is running before executing local model benchmarks.

## Running the Benchmark

Execute:

```bash
python main.py
```

The application evaluates all configured models and generates reports.

## Refreshing Existing Reports

To regenerate the summary using previously saved benchmark results without making new model calls:

```bash
python refresh_summary.py
```

## Running Automated Tests

Execute:

```bash
python -m pytest -v
```

## Benchmark Methodology

The benchmark uses:

- 3 AI models
- 3 common questions
- 3 trials per question
- 27 total model requests

### Performance Metrics

| Metric | Description |
|---|---|
| Total Requests | Number of benchmark attempts |
| Success Rate | Percentage of successful requests |
| Average Latency | Mean response time |
| Minimum Latency | Fastest response time |
| Maximum Latency | Slowest response time |
| Average Word Count | Average response length |
| Keyword Coverage | Basic overlap between question keywords and response words |

## Benchmark Results

Results from one local benchmark run:

| Model | Success Rate | Average Latency | Keyword Coverage |
|---|---:|---:|---:|
| Gemini | 100% | 3.589 sec | 0.79 |
| Llama | 100% | 46.820 sec | 0.78 |
| Qwen | 100% | 37.818 sec | 0.69 |

These results are specific to the test environment and benchmark run. They should not be interpreted as universal model performance rankings.

## Limitations

- Keyword coverage is a basic lexical matching metric, not semantic evaluation.
- The benchmark does not independently verify factual accuracy.
- Latency depends on hardware, network conditions, provider load, and model configuration.
- Results can vary between runs.
- The benchmark uses a small set of questions.

## Future Improvements

- Semantic response evaluation
- Factual accuracy testing
- Token usage and cost tracking
- Additional AI providers
- Visual comparison dashboard
- Larger benchmark datasets
- Exportable performance reports

## Author

**Priyanshu Balayan**

AI Engineering | Agentic AI | Model Evaluation

## Project Purpose

This project demonstrates practical skills in AI model integration, benchmarking, performance measurement, Python engineering, automated testing, and report generation.
