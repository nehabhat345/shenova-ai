"""
Run Shenova against the complete GAIA 2023 test split and create the
official JSONL submission format.

This script does NOT upload anything to Hugging Face.
It only generates a local submission file for manual review/upload.
"""

import json
import os
from pathlib import Path

from huggingface_hub import snapshot_download
from datasets import load_dataset

from shenova.agent import ShenovaAgent


DATASET_REPO = "gaia-benchmark/GAIA"
YEAR = "2023"

LEVEL_CONFIGS = [
    "2023_level1",
    "2023_level2",
    "2023_level3",
]

EXPECTED_COUNTS = {
    "2023_level1": 93,
    "2023_level2": 159,
    "2023_level3": 49,
}

OUTPUT_DIR = Path("gaia_runs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_full_test():
    print("Downloading/accessing GAIA dataset cache...")

    data_dir = snapshot_download(
        repo_id=DATASET_REPO,
        repo_type="dataset"
    )

    all_rows = []

    for config in LEVEL_CONFIGS:
        print(f"Loading {config} test split...")

        dataset = load_dataset(
            data_dir,
            config,
            split="test"
        )

        expected = EXPECTED_COUNTS[config]

        if len(dataset) != expected:
            raise RuntimeError(
                f"{config}: expected {expected} questions, "
                f"but loaded {len(dataset)}."
            )

        all_rows.extend(dataset)

    if len(all_rows) != 301:
        raise RuntimeError(
            f"Expected 301 total GAIA test questions, "
            f"but loaded {len(all_rows)}."
        )

    task_ids = [row["task_id"] for row in all_rows]

    if len(task_ids) != len(set(task_ids)):
        raise RuntimeError("Duplicate task_id detected.")

    return data_dir, all_rows


def resolve_attachment(data_dir, row):
    file_path = row.get("file_path")

    if not file_path:
        return None

    path = Path(data_dir) / file_path

    if path.exists():
        return str(path)

    # Some older dataset representations expose file_name instead.
    file_name = row.get("file_name")

    if file_name:
        candidates = [
            Path(data_dir) / str(file_name),
            Path(data_dir) / "2023" / "test" / str(file_name),
        ]

        for candidate in candidates:
            if candidate.exists():
                return str(candidate)

    print(
        f"WARNING: attachment not found for {row['task_id']}: "
        f"{file_path}"
    )

    return None


def main():
    data_dir, questions = load_full_test()

    print()
    print("=" * 70)
    print("FULL GAIA TEST")
    print("=" * 70)
    print(f"Total questions: {len(questions)}")
    print("Level 1: 93")
    print("Level 2: 159")
    print("Level 3: 49")
    print("=" * 70)
    print()

    agent = ShenovaAgent()

    timestamp = __import__("datetime").datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    output_file = (
        OUTPUT_DIR /
        f"gaia_2023_test_submission_{timestamp}.jsonl"
    )

    run_file = (
        OUTPUT_DIR /
        f"gaia_2023_test_run_{timestamp}.json"
    )

    results = []
    submission_count = 0

    for index, row in enumerate(questions, start=1):

        task_id = row["task_id"]
        question = row["Question"]
        level = int(row["Level"])

        attachment = resolve_attachment(
            data_dir,
            row
        )

        files = [attachment] if attachment else []

        print()
        print("=" * 70)
        print(f"Question {index}/{len(questions)} | Level {level}")
        print(f"Task ID: {task_id}")
        print(f"Question: {question}")
        print(f"Attachment: {attachment}")
        print("=" * 70)

        try:
            answer = agent.solve(
                question,
                files
            )

            if answer is None:
                answer = ""

            answer = str(answer).strip()

        except Exception as e:
            print("QUESTION FAILURE:", e)
            answer = ""

        record = {
            "task_id": task_id,
            "model_answer": answer,
        }

        # reasoning_trace is optional, so we intentionally omit it.
        results.append({
            "task_id": task_id,
            "model_answer": answer,
            "level": level,
        })

        with output_file.open(
            "a",
            encoding="utf-8"
        ) as f:
            f.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )

        submission_count += 1

        print()
        print("MODEL ANSWER:")
        print(answer)

    # Save a review-friendly copy with level information.
    with run_file.open(
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            results,
            f,
            indent=4,
            ensure_ascii=False
        )

    print()
    print("=" * 70)
    print("GAIA RUN COMPLETE")
    print("=" * 70)
    print(f"Questions processed: {submission_count}")
    print(f"Submission file: {output_file}")
    print(f"Review file:      {run_file}")
    print()
    print("IMPORTANT:")
    print("The submission file is NOT uploaded automatically.")
    print("Review it before using the official GAIA leaderboard.")
    print("=" * 70)


if __name__ == "__main__":
    main()
