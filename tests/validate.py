import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from retrieval import RetrievalPipeline

pipeline = RetrievalPipeline()
results = []

def record(test_id, case, expected, observed, passed):
    results.append({
        "test_id": test_id,
        "test_case": case,
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": "evidence/validation-results.txt"
    })

# T01: Normal retrieval
normal = pipeline.retrieve("How do I reset access?")
normal_ok = (
    normal["status"] == "success"
    and bool(normal["results"])
    and normal["results"][0]["section"] == "Access"
)
record(
    "T01", "Normal input",
    "Retrieve an Access document for reset access",
    (
        f"{normal['results'][0]['document_id']} "
        f"({normal['results'][0]['section']})"
        if normal["results"] else normal["status"]
    ),
    normal_ok
)

# T02: Empty input
empty = pipeline.retrieve("")
empty_ok = empty["status"] == "abstain" and not empty["results"]
record(
    "T02", "Missing or empty input",
    "Abstain and return no results",
    f"{empty['status']}; results={len(empty['results'])}",
    empty_ok
)

# T03: Constraint violation
try:
    pipeline.retrieve("reset access", top_k=0)
    invalid_observed = "No exception raised"
    invalid_ok = False
except ValueError as error:
    invalid_observed = f"ValueError: {error}"
    invalid_ok = True

record(
    "T03", "Constraint violation",
    "Reject top_k=0 with ValueError",
    invalid_observed,
    invalid_ok
)

output_file = ROOT / "evidence" / "validation-results.csv"
with output_file.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "test_id", "test_case", "expected",
            "observed", "pass_fail", "evidence"
        ]
    )
    writer.writeheader()
    writer.writerows(results)

log_file = ROOT / "evidence" / "validation-results.txt"
with log_file.open("w", encoding="utf-8") as file:
    file.write("SWYNEX TASK 2 - VALIDATION EVIDENCE\n")
    file.write("=" * 45 + "\n")
    for item in results:
        file.write(json.dumps(item, indent=2) + "\n\n")

print("\nVALIDATION SUMMARY")
print("=" * 35)
for item in results:
    print(
        f"{item['test_id']} | {item['test_case']} | "
        f"{item['pass_fail']}"
    )

passed = sum(item["pass_fail"] == "PASS" for item in results)
print(f"\nPassed: {passed}/{len(results)}")
print(f"CSV: {output_file}")
print(f"Evidence: {log_file}")

if passed != len(results):
    sys.exit(1)
