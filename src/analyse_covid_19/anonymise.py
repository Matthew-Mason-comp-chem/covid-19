import pandas as pd
import hashlib
import secrets
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = bytes.fromhex(os.environ["Patient_ID_Key"])

data = pd.read_excel("data/synthetic_covid19_uk_clinical_metadata_500.xlsx")

names = data["Patient name"]


