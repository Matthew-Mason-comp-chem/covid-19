"""Task 2 and task 3. Inspect the task 1 work file, write the task 2 work file,
and separate that file into one CSV for each kind of data.

Complete the functions marked below. The comments inside each one say what it must do.
"""

import csv
from pathlib import Path

# The project folder.
ROOT = Path(__file__).resolve().parents[2]
# Write the path of the task 1 work file. It is in the output folder.
WORK_FILE = ROOT / ""
# Write the path of the column dictionary. It is in the docs folder.
DICTIONARY = ROOT / ""
# Write the path of the task 2 work file. Save it in the output folder.
TASK2_FILE = ROOT / ""
# Write the path of the summary file. Save it in the output folder.
SUMMARY_FILE = ROOT / ""
# The task 3 files are saved in the output folder.
OUTPUT_DIR = ROOT / ""

# The columns for each output file are listed in the instructions.
# Map each output file name to those column names.
FILE_COLUMNS = {}


def read_work_file(path: Path) -> tuple[list[str], list[list[str]]]:
    # Read the task 1 work file.
    # Return the headers and the data rows.
    raise NotImplementedError("Write the function described above.")


def read_dictionary(path: Path) -> dict[str, dict]:
    # Read the column dictionary.
    # Keep the table, term, unit, kind, visit, category, procedure, and specimen for each column.
    raise NotImplementedError("Write the function described above.")


def corrected_value(header: str, value: str) -> str:
    # Inspect this cell.
    # Return it unchanged when you keep it.
    # Return a replacement when you change it.
    raise NotImplementedError("Write the function described above.")


def summary_rows(headers: list[str], original_rows: list[list[str]], corrected_rows: list[list[str]]) -> list[dict]:
    # Where a value changed, record the row, the Patient ID, the column, what you found, and what you changed.
    # Return no rows when nothing changed.
    raise NotImplementedError("Write the function described above.")


def terms(value: str) -> list[str]:
    # Return the terms to write from this cell.
    # Return one term when the cell holds one term.
    raise NotImplementedError("Write the function described above.")


def written_value(kind: str, term: str, value: str) -> str | None:
    # Return nothing when the cell is empty.
    # Where the cell says Yes, return the term. Do not return Yes.
    # Otherwise return the cell.
    raise NotImplementedError("Write the function described above.")


def output_rows(headers: list[str], corrected_rows: list[list[str]], dictionary: dict[str, dict]) -> dict[str, list[dict]]:
    # Build the rows for each output file.
    # One row holds one term.
    # Every row has the Patient ID. The visit number comes from the dictionary.
    # A dose, date, or product that belongs with a term goes on that same row.
    # When a row has a visit number and no date of its own, write the date of that visit.
    # A unit goes in its own column when the dictionary gives one.
    # Copy category, procedure, and specimen from the dictionary when the output file has that column.
    # Each file has a note column. Leave the note blank.
    raise NotImplementedError("Write the function described above.")


def write_work_file(path: Path, headers: list[str], rows: list[list[str]]) -> None:
    # Write the task 2 work file.
    raise NotImplementedError("Write the function described above.")


def write_summary(path: Path, rows: list[dict]) -> None:
    # Write the summary file only when you have a change to record.
    raise NotImplementedError("Write the function described above.")


def write_output_files(directory: Path, tables: dict[str, list[dict]]) -> None:
    # Write each output file named in the instructions.
    raise NotImplementedError("Write the function described above.")


def main() -> None:
    headers, original_rows = read_work_file(WORK_FILE)
    dictionary = read_dictionary(DICTIONARY)
    corrected_rows = [
        [corrected_value(header, value) for header, value in zip(headers, row)]
        for row in original_rows
    ]
    found = summary_rows(headers, original_rows, corrected_rows)
    write_work_file(TASK2_FILE, headers, corrected_rows)
    write_summary(SUMMARY_FILE, found)
    tables = output_rows(headers, corrected_rows, dictionary)
    write_output_files(OUTPUT_DIR, tables)
    print(f"patients {len(corrected_rows)}")
    print(f"changes {len(found)}")
    print(f"wrote {TASK2_FILE}")
    if found:
        print(f"wrote {SUMMARY_FILE}")
    for name in FILE_COLUMNS:
        print(f"wrote {OUTPUT_DIR / (name + '.csv')} {len(tables[name])}")


if __name__ == "__main__":
    main()
