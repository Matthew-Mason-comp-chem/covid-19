"""Task 1. Read the clinical metadata, replace the patient name with a Patient ID,
and write the research file and the NHS key file.

Complete the functions marked below. The comments inside each one say what it must do.
"""

import csv
from datetime import date
from pathlib import Path

from openpyxl import Workbook, load_workbook

# The project folder.
ROOT = Path(__file__).resolve().parents[2]
# Write the path of the clinical metadata you were given. It is in the data folder.
SOURCE = ROOT / ""
# Write the path of the work file. Save it in the output folder.
WORK_FILE = ROOT / ""
# Write the path of the key file. Save it in the output folder.
KEY_FILE = ROOT / ""


def as_date(value):
    # Inspect the data file and return the calendar date from this cell.
    # A cell can already hold a date, or the date can be written in the cell as text.
    # When the cell is empty, return None. Leave the output blank. Do not invent a date.
    raise NotImplementedError("Write the date function described above.")


def patient_id(name):
    # Build a Patient ID from the patient name.
    # Inspect the patient names before you build the ID.
    # Use a cryptographic hash from the Python standard library.
    # The same name must always produce the same ID, including when the script is run again.
    # Do not use the built-in hash function.
    # Return the ID as text.
    raise NotImplementedError("Write the Patient ID function described above.")


def year_and_month(value: date) -> str:
    # The date of birth in the work file must not include the day.
    # Keep the year and the month from a calendar date.
    # Write the year, a hyphen, and the month as two digits.
    return f"{value.year:04d}-{value.month:02d}"


def is_date_column(header: str) -> bool:
    return header == "Date of birth" or header.startswith("Date of ") or header.endswith(" - date")


def cell_text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, float):
        rendered = format(value, "f").rstrip("0").rstrip(".")
        return rendered if rendered not in ("", "-") else "0"
    if isinstance(value, int) and not isinstance(value, bool):
        return str(value)
    return str(value)


def read_table(path: Path) -> tuple[list[str], list[tuple]]:
    workbook = load_workbook(path, read_only=True, data_only=False)
    if "patient_data" not in workbook.sheetnames:
        workbook.close()
        raise ValueError("clinical metadata has no patient_data sheet")
    sheet = workbook["patient_data"]
    rows = sheet.iter_rows(values_only=True)
    headers = [header for header in next(rows)]
    records = [row for row in rows if any(value is not None for value in row)]
    workbook.close()
    return headers, records


def build_outputs(headers: list[str], records: list[tuple]) -> tuple[list[str], list[list[str]], list[dict]]:
    if "Patient name" not in headers or "NHS number" not in headers or "Date of birth" not in headers:
        raise ValueError("clinical metadata is missing Patient name, Date of birth, or NHS number")
    name_index = headers.index("Patient name")
    birth_index = headers.index("Date of birth")
    nhs_index = headers.index("NHS number")
    work_headers = ["Patient ID" if header == "Patient name" else header for header in headers]
    work_headers = [header for header in work_headers if header != "NHS number"]
    work_rows = []
    key_rows = []
    seen_ids = set()
    for row_number, record in enumerate(records, start=2):
        identifier = patient_id(record[name_index])
        if identifier in seen_ids:
            raise ValueError(f"row {row_number}: Patient ID is not unique")
        seen_ids.add(identifier)
        row_values = []
        for header, value in zip(headers, record):
            if not is_date_column(header):
                row_values.append(value)
                continue
            try:
                row_values.append(as_date(value))
            except ValueError as error:
                raise ValueError(f"row {row_number}, {header}: {error}") from error
        birth = row_values[birth_index]
        if birth is None:
            raise ValueError(f"row {row_number}: date of birth is empty")
        key_rows.append(
            {
                "Patient ID": identifier,
                "Patient name": str(record[name_index]),
                "Date of birth": birth.isoformat(),
                "NHS number": str(record[nhs_index]),
            }
        )
        work_row = []
        for header, value in zip(headers, row_values):
            if header == "NHS number":
                continue
            if header == "Patient name":
                work_row.append(identifier)
            elif header == "Date of birth":
                work_row.append(year_and_month(value))
            elif is_date_column(header) and isinstance(value, date):
                work_row.append(value.strftime("%Y-%m-%d"))
            else:
                work_row.append(cell_text(value))
        work_rows.append(work_row)
    return work_headers, work_rows, key_rows


def write_work_file(headers: list[str], rows: list[list[str]]) -> None:
    with WORK_FILE.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        writer.writerows(rows)


def write_key_file(rows: list[dict]) -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "patient_key"
    columns = ["Patient ID", "Patient name", "Date of birth", "NHS number"]
    sheet.append(columns)
    for row in rows:
        sheet.append([row[column] for column in columns])
    for excel_row in sheet.iter_rows(min_row=2, max_row=sheet.max_row, max_col=4):
        for cell in excel_row:
            cell.number_format = "@"
    workbook.save(KEY_FILE)
    workbook.close()


def main() -> None:
    headers, records = read_table(SOURCE)
    work_headers, work_rows, key_rows = build_outputs(headers, records)
    write_work_file(work_headers, work_rows)
    write_key_file(key_rows)
    print(f"patients {len(work_rows)}")
    print(f"wrote {WORK_FILE}")
    print(f"wrote {KEY_FILE}")


if __name__ == "__main__":
    main()
