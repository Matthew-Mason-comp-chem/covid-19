import pandas as pd
import hashlib
import secrets
import os
from dotenv import load_dotenv
import unicodedata

load_dotenv()

SECRET_KEY = bytes.fromhex(os.environ["Patient_ID_Key"])

data = pd.read_excel("data/synthetic_covid19_uk_clinical_metadata_500.xlsx")

names = data["Patient name"]

def patient_id(name: str) -> str:
    name = unicodedata.normalize("NFC", name)
    name = " ".join(name.casefold().split())

    return hashlib.blake2b(
        name.encode("utf-8"),
        key=SECRET_KEY,
        digest_size=16
    ).hexdigest()

# add a new column with patient id
data["patient_id"] = data["Patient name"].apply(patient_id)
# remove column with patient name
data = data.drop(columns=["Patient name", "NHS number"])

print(data.head())

data.to_csv("output/clinical_metadata_task1_output.csv", index=False)