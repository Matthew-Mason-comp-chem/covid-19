# Clinical metadata data management

Imagine that a clinician has provided you with a small, representative dataset with COVID-19 patient's metadat, and asked you to transform it into a more human-readable format to facilitate future data analysis. For this exercise, the clinician has already harmonised the clinical metadata using appropriate ontologies, so you can assume that the data provided is accurate and consistent.

Your task is to develop a simple, reusable data-wrangling workflow. As the processed data may eventually be loaded into a database alongside additional datasets in the future, it is important to ensure that your scripts are robust to process any future datasets following the same input format, without requiring manual modifications.

The dataset provided for this exercise is entirely synthetic. All patient names, NHS numbers, clinical information and other associated data are generated and do not represent or relate to any real individuals or actual patient records.


The file you receive is `data/synthetic_covid19_uk_clinical_metadata_500.xlsx`. One row is one patient.

## Task 1. Anonymise the clinical metadata

- Inspect the clinical metadata before you change it. The file has data quality issues.
- Anonymise the dataset by building a Patient ID from the patient name. Use a cryptographic hash from the Python standard library. The same name must always give the same ID when the script is run again. Do not use Python's built-in hash function.
- Save the work file as `output/clinical_metadata_task1_output.csv`. This is the file you work with from here. Its date of birth is the year and the month only, written as YYYY-MM.
- Also save a separate key file, `output/clinical_metadata patient_identity_key.xlsx`. Its columns are Patient ID, Patient name, Date of birth, and NHS number. The date of birth in the key file is the full date. The Patient ID is the key that links a row back to a person.
- The key file contains direct identifiers. Under NHS data governance it stays with the NHS organisation that holds the record, whether that is the GP clinic or the hospital. It is not the file you use for the rest of the analysis, and it is not the file you share as the research dataset.
- A template is in `scripts/template/clinical_metadata_task1_template.py`. You may complete that script, or write your own Python. The comments inside the unfinished functions say what those functions must do.
- Do not overwrite the clinical metadata you were given. Write the two new files.

## Task 2. Inspect the work file

The same script does task 2 and task 3. A template is in `scripts/template/clinical_metadata_task2_3_template.py`. You may complete that script, or write your own Python. The comments inside the unfinished functions say what those functions must do.

- Inspect `output/clinical_metadata_task1_output.csv`. You may have missed some data quality issue.
- Save the work file as `output/clinical_metadata_task2_output.csv`, even when you change nothing. This is the file you split in task 3.
- Where you change a value, record the row, the Patient ID, the column, what you found, and what you changed in `output/data_quality_summary.csv`.
- Create that summary file only when you have a change to record.

## Task 3. Separate each kind of data into its own file

The work file has one row per patient and a separate column for every value. The same columns are repeated for visit 1, visit 2, and visit 3. Counting visits, conditions, medicines, or measurements means searching across those columns. Separate the columns so that each value is one row in the file for that kind of data. The report in task 4 uses these files.

The column dictionary is `docs/clinical_metadata_column_dictionary.csv`. It lists every column in the work file. `table` is the output file that column belongs to. `term` and `unit` are the term and the unit once they have been separated. `kind` says what the cell holds. `category` says whether a condition is a comorbidity or a diagnosis. `procedure` and `specimen` name the procedure or specimen connected to that column, when there is one.

Every output row carries the Patient ID from that patient. `visit` in the dictionary is the visit number to write on that row. It is 1, 2, or 3, or blank when the value is not tied to a visit. The same patient can have a visit 1 row and a visit 2 row. Those are different rows. A row belongs to visit 1 when its Patient ID and its visit number both match the visit 1 row in `visit.csv`. When a row has a visit number, its date is the date of that visit. When a row has a date and no visit, the date belongs to that row. Leave both blank when the row has neither. A value with a blank visit belongs to the patient only. Patient ID and visit number are how you relate one file to another. The setting stays on `visit.csv`.

- Split `output/clinical_metadata_task2_output.csv`.
- Each row you write holds one term.
- Where the dictionary gives a unit, put the term and the unit in separate columns. Inspect each unit before you write it.
- Write the CSV files with plain letters and numbers.
- Where the dictionary gives a category, a procedure, or a specimen, write it on the output row. Leave it blank when the dictionary leaves it blank.
- Write a row only when the cell has a value. Do not write a row for an empty cell.
- Where the cell says Yes, write the term. Do not write Yes. A dose, date, or product that belongs with that term goes on the same row.
- Every file has a note column. Use it for anything you need to record about that row. Leave it blank when you have nothing to record.

Save these files:

- `output/patient.csv` — Patient ID, Date of birth, note
- `output/demographic.csv` — Patient ID, term, value, unit, note
- `output/allergy.csv` — Patient ID, term, value, note
- `output/condition.csv` — Patient ID, visit, date, term, value, category, note. Visit is blank for a condition that is not tied to a visit. Category is comorbidity or diagnosis.
- `output/immunisation.csv` — Patient ID, visit, date, term, value, product, note
- `output/visit.csv` — Patient ID, visit, setting, date, note
- `output/observation.csv` — Patient ID, visit, date, term, note
- `output/procedure.csv` — Patient ID, visit, date, term, value, note
- `output/device.csv` — Patient ID, visit, date, term, value, procedure, note
- `output/specimen.csv` — Patient ID, visit, date, term, value, procedure, note
- `output/medication.csv` — Patient ID, visit, date, term, value, dose, unit, note
- `output/measurement.csv` — Patient ID, visit, date, term, value, unit, specimen, procedure, note

## Task 4. Report

Use the CSV files you saved in task 3.

Write either a Python script, a Jupyter notebook, or a marimo notebook.

- The Python script saves each report table as a CSV file and each graph as a PNG file in the output folder.
- The Jupyter notebook or marimo notebook shows the tables and the graphs in the notebook.

Count people, not rows. One person can have the same term on more than one visit. Say on each figure whether the count is people, doses, or visits. The vaccine product chart counts doses, because one person can receive more than one product. The spider chart counts visits, and shows how many visits contributed to each measurement.

Analyses needed:

- Confirmed COVID-19 by month. Use the earliest date for each person. Draw a line chart.
- Common comorbidities. Use the rows whose category is comorbidity. Draw a bar chart.
- Medicines recorded for people who have a confirmed COVID-19 diagnosis. Draw a bar chart.
- Symptoms. Draw a bar chart.
- COVID-19 vaccination. Count how many people received dose 1, how many received dose 2, and how many received a booster. Draw a bar chart. Draw a second bar chart of the recorded doses by vaccine product.
- Vaccination status of every person. The groups must not overlap: no dose, dose 1 only, dose 1 and dose 2, and booster. Draw a pie chart.
- Mild COVID-19 and severe COVID-19. Use oxygen saturation, respiratory rate, lymphocyte count, and C-reactive protein from the same visit as the diagnosis. Scale each measurement across the values recorded for that measurement, so the axes can share one chart. Do not scale the two medians against each other. Draw a spider chart, and show the unscaled median beside it.
