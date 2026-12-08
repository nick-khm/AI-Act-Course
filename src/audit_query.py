import argparse
import json
from pathlib import Path

LOG_FILE = Path("logs/audit.jsonl")


def find_prediction(request_id: str) -> dict | None:
    with LOG_FILE.open() as f:
        for line in f:
            entry = json.loads(line)

            if entry["request_id"] == request_id:
                return entry

    return None


def main():
    parser = argparse.ArgumentParser(
        description="Search prediction audit logs"
    )
    parser.add_argument("--request_id", required=True)
    args = parser.parse_args()

    entry = find_prediction(args.request_id)

    if entry is None:
        print("Prediction not found")
        return

    print(f"Request ID      : {entry['request_id']}")
    print(f"Timestamp       : {entry['timestamp']}")
    print(f"Prediction      : {entry['prediction']}")
    print(f"Confidence      : {entry['confidence']}")
    print(f"Latency (ms)    : {entry['latency_ms']}")

    print("\n--- Model Metadata ---\n")

    print(f"Model Version   : {entry['model_version']}")
    print(f"MLflow Run ID   : {entry['mlflow_run_id']}")
    print(f"Git SHA         : {entry['git_sha']}")

    print("\n--- User ---\n")

    print(f"User Pseudonym  : {entry['user_id_pseudo']}")
    print(f"Input Hash      : {entry['input_hash']}")

    print("\n--- Documentation ---\n")

    print("Model Card      : ./docs/conformity/v1.0.0/model_card.md")


if __name__ == "__main__":
    main()
