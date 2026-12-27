
import json
import time
from pathlib import Path

import httpx

BASE_DIR = Path(__file__).resolve().parent

QUESTIONS_FILE = BASE_DIR / "test_questions.json"
RESULTS_FILE = BASE_DIR / "evaluation_results.json"

API_URL = "https://finbase-customer-support-assistant-troo.onrender.com/api/chat"


def run_evaluation():

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    results = []

    successful = 0
    failed = 0
    source_matches = 0
    source_tests = 0

    print("=" * 50)
    print("FinBase RAG Evaluation")
    print("=" * 50)

    for item in questions:

        question = item["question"]
        expected_source = item["expected_source"]

        print(f"\nTesting Question {item['id']}")
        print(question)

        start_time = time.perf_counter()

        try:
            response = httpx.post(
                API_URL,
                json={"question": question},
                timeout=120.0
            )

            response.raise_for_status()

            data = response.json()

            elapsed = round(
                time.perf_counter() - start_time, 2
            )

            answer = data.get("answer", "")

            sources = data.get(
                "sources", data.get("citations", [])
            )

            source_match = None

            if expected_source is not None:

                source_tests += 1

                source_match = (
                    expected_source.lower()
                    in json.dumps(sources).lower()
                )

                if source_match:
                    source_matches += 1

            successful += 1

            results.append({
                "id": item["id"],
                "question": question,
                "expected_source": expected_source,
                "answer": answer,
                "sources": sources,
                "source_match": source_match,
                "response_time": elapsed,
                "status": "success"
            })

            print("Response received")
            print("Source match:", source_match)
            print("Response time:", elapsed, "seconds")

        except Exception as error:

            failed += 1

            results.append({
                "id": item["id"],
                "question": question,
                "status": "failed",
                "error": str(error)
            })

            print("Error:", error)

            if isinstance(error, httpx.HTTPStatusError):
                if error.response.status_code in (429, 503):
                    print("API unavailable or rate limited.")
                    break

        time.sleep(2)

    summary = {
        "total_questions": len(questions),
        "attempted": len(results),
        "successful_requests": successful,
        "failed_requests": failed,
        "source_matches": source_matches,
        "source_tests": source_tests,
        "source_match_rate": round(
            source_matches / source_tests * 100, 2
        ) if source_tests else None
    }

    report = {
        "summary": summary,
        "results": results
    }

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("\n" + "=" * 50)
    print("EVALUATION SUMMARY")
    print("=" * 50)

    for key, value in summary.items():
        print(f"{key}: {value}")

    print("\nResults saved to:", RESULTS_FILE)


if __name__ == "__main__":
    run_evaluation()
