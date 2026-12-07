import pandas as pd
from datetime import date, datetime, timedelta

df = pd.read_csv("output/clinical_metadata_task1_output.csv")

def clean_date(date: str) -> str:
    formats = [
        "%Y-%m-%d",
        "%Y%m%d",
        "%d/%m/%y",
        "%Y-%m-%d %H:%M:%S"
    ]

    for format in formats:
        try:
            d = datetime.strptime(date, format)

            if format == "%d/%m/%y" and d.year >= 2000:
                d = d.replace(year=d.year - 100)

            return d.strftime("%Y-%m")

        except ValueError:
            continue

    raise ValueError(f"Unknown date format: {s}")
    
# fixing dates
# some are american , some include time, some include "19**" some don't 
dates = df["Date of birth"]


print(dates)

df["Date of birth"] = df["Date of birth"].apply(clean_date)

dates = df["Date of birth"]
print(dates)

df.to_csv("output/clinical_metadata_task1_output.csv", index=False)