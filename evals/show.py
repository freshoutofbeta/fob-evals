"""Put one ticket, its label and the original model answer on screen."""
import argparse
import json
from pathlib import Path

from .graders import diagnose
from .report import differences, read_rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("case_id")
    args = parser.parse_args()

    def find(filename):
        rows = read_rows(args.folder / filename)
        for row in rows:
            if row["id"] == args.case_id:
                return row
        parser.error(f"{args.case_id} missing from {filename}")

    case = find("cases.jsonl")
    answer = find("raw.jsonl")
    print(case["input"])
    print("\nExpected", json.dumps(case["expected"], indent=2))
    print("\nReceived", answer.get("error") or answer["text"])
    if "error" in answer:
        return
    verdict = diagnose(answer["text"], case["expected"])
    print("\nPASS" if verdict["passed"] else "\nFAIL", *verdict["errors"])
    if verdict["diffs"]:
        print(differences(verdict["diffs"]))
    if verdict.get("inside_fence"):
        print("Inside fence only —", differences(verdict["inside_fence"]))


if __name__ == "__main__":
    main()
