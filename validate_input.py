import csv
import sys
from pathlib import Path


def validate_csv(file_path):
    path = Path(file_path)

    if not path.exists():
        print("FAIL: Input file does not exist.")
        return False

    if path.stat().st_size == 0:
        print("FAIL: Input file is empty.")
        return False

    try:
        with path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_fields = {
                "case_id",
                "intent",
                "question",
                "reference_answer",
                "expected_action",
            }

            if not reader.fieldnames:
                print("FAIL: CSV header is missing.")
                return False

            missing_fields = required_fields - set(reader.fieldnames)

            if missing_fields:
                print(f"FAIL: Missing columns: {missing_fields}")
                return False

            rows = list(reader)

            if not rows:
                print("FAIL: CSV has no data rows.")
                return False

            for row_number, row in enumerate(rows, start=2):
                if not row.get("question", "").strip():
                    print(f"FAIL: Question is empty at row {row_number}.")
                    return False

        print(f"PASS: Input is valid. {len(rows)} records found.")
        return True

    except Exception as error:
        print(f"FAIL: Could not read CSV: {error}")
        return False


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python validate_input.py <csv_file>")
        sys.exit(1)

    result = validate_csv(sys.argv[1])
    sys.exit(0 if result else 1)