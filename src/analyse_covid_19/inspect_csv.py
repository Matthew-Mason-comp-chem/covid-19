"""Inspect the clinical metadata work CSV and report findings by column."""

import argparse
import csv
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
import typing


ROOT = Path(__file__).resolve().parents[2]
WORK_FILE = ROOT / "output" / "clinical_metadata_task1_output.csv"
DICTIONARY = ROOT / "docs" / "clinical_metadata_column_dictionary.csv"
MISSING_VALUES = {"", "n/a", "nan", "null"}
CATEGORY_KINDS = {"category", "product", "result", "setting"}
FORMAT_ISSUES = {
    "date": "unsupported or invalid date format",
    "number": "invalid numeric format",
    "dose": "invalid numeric format",
    "yes or blank": "expected Yes or a blank",
}
NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")
DATE_FORMATS = {
    "YYYY-MM": (re.compile(r"[0-9]{4}-[0-9]{2}"), "%Y-%m"),
    "YYYY-MM-DD": (re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}"), "%Y-%m-%d"),
    "YYYY-MM-DD HH:MM:SS": (
        re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}"),
        "%Y-%m-%d %H:%M:%S",
    ),
}


def read_columns(path: Path) -> dict[str, list[str]]:
    """Read raw CSV fields as strings, preserving their original formatting."""
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        headers = next(reader, [])
        if not headers or any(not header.strip() for header in headers):
            raise ValueError("CSV must have a header row with no blank column names")
        if len(set(headers)) != len(headers):
            raise ValueError("CSV contains duplicate column names")

        columns = {header: [] for header in headers}
        for row_number, row in enumerate(reader, start=2):
            if len(row) != len(headers):
                raise ValueError(
                    f"Row {row_number} has {len(row)} fields, expected {len(headers)}"
                )
            for header, value in zip(headers, row):
                columns[header].append(value)
    return columns


def is_missing(value: str) -> bool:
    return value.strip().casefold() in MISSING_VALUES


def check_for_missing_values(col: typing.Iterable[str]) -> int:
    """Count empty, whitespace-only, and common null marker values."""
    return sum(is_missing(value) for value in col)


def date_format(value: str, date_of_birth: bool) -> typing.Optional[str]:
    """Identify a valid date format for the work CSV."""
    expected = ("YYYY-MM",) if date_of_birth else ("YYYY-MM-DD", "YYYY-MM-DD HH:MM:SS")
    for label in expected:
        pattern, date_pattern = DATE_FORMATS[label]
        if pattern.fullmatch(value):
            try:
                datetime.strptime(value, date_pattern)
            except ValueError:
                return None
            return label
    return None


def check_column_formats(
    header: str, col: typing.Iterable[str], kind: str
) -> tuple[list[int], Counter[str]]:
    """Return invalid record numbers and counts of valid date formats."""
    invalid_rows = []
    date_formats = Counter()
    for row_number, value in enumerate(col, start=2):
        if kind == "yes or blank":
            valid = not value.strip() or value == "Yes"
        elif is_missing(value):
            continue
        elif kind == "date":
            label = date_format(value, date_of_birth=header == "Date of birth")
            valid = label is not None
            if label is not None:
                date_formats[label] += 1
        elif kind in ("number", "dose"):
            valid = NUMBER.fullmatch(value) is not None
        else:
            valid = value == value.strip()

        if not valid:
            invalid_rows.append(row_number)
    return invalid_rows, date_formats


def count_category_variants(col: typing.Iterable[str]) -> int:
    """Count labels written with inconsistent capitalisation or internal spacing."""
    variants = defaultdict(set)
    for value in col:
        if not is_missing(value):
            label = value.strip()
            variants[" ".join(label.casefold().split())].add(label)
    return sum(len(forms) > 1 for forms in variants.values())


def inspect_csv(path: Path, dictionary_path: Path = DICTIONARY) -> None:
    columns = read_columns(path)
    with dictionary_path.open(encoding="utf-8-sig", newline="") as handle:
        kinds = {row["column_header"]: row["kind"] for row in csv.DictReader(handle)}
    kinds.setdefault("patient_id", "identifier")

    total_rows = len(next(iter(columns.values())))
    print(f"Inspected {total_rows} data rows across {len(columns)} columns.")
    print("Row numbers refer to CSV records, with the header as row 1.")
    print("\nMissing values by column")
    id_header = "patient_id" if "patient_id" in columns else "Patient ID"
    required = {"Date of birth", id_header}
    for header in sorted(required - columns.keys()):
        print(f"  {header} (required column absent)")
    for header, col in columns.items():
        missing = check_for_missing_values(col)
        if missing or header in required:
            note = ""
            if header in required:
                note = " (required field)"
            elif kinds.get(header) == "yes or blank":
                note = " (blanks expected)"
            print(f"  {header}: {missing}/{total_rows}{note}")

    print("\nColumn format issues")
    issue_count = 0
    for header, col in columns.items():
        kind = kinds.get(header, "text")
        invalid_rows, date_formats = check_column_formats(header, col, kind)
        if invalid_rows:
            locations = ", ".join(map(str, invalid_rows))
            reason = FORMAT_ISSUES.get(kind, "surrounding whitespace")
            print(f"  {header}: {reason} at rows {locations}")
        mixed_dates = len(date_formats) > 1
        if mixed_dates:
            formats = ", ".join(f"{label} ({count})" for label, count in date_formats.items())
            print(f"  {header}: mixed date formats, {formats}")
        category_variants = count_category_variants(col) if kind in CATEGORY_KINDS else 0
        if category_variants:
            print(
                f"  {header}: inconsistent capitalisation or spacing "
                f"({category_variants} affected)"
            )
        if invalid_rows or mixed_dates or category_variants:
            issue_count += 1
    print(f"Format issues in {issue_count} columns.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", nargs="?", type=Path, default=WORK_FILE)
    args = parser.parse_args()
    try:
        inspect_csv(args.csv_path)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Could not inspect CSV: {error}\n")


if __name__ == "__main__":
    main()
