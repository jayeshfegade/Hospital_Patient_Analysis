import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "..", "data", "hospital_data.csv")

print("CSV PATH IS:", CSV_PATH)
print("CSV EXISTS:", os.path.exists(CSV_PATH))

df = pd.read_csv(CSV_PATH)

# Clean column names (BEST PRACTICE)
df.columns = df.columns.str.strip().str.replace(" ", "_")

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nALL COLUMN NAMES:")
print(df.columns.tolist())

print("\nAverage Length of Stay by Condition:")
print(df.groupby("Condition")["Length_of_Stay"].mean())

print("\nReadmission Count:")
print(df["Readmission"].value_counts())

print("\nOutcome Distribution:")
print(df["Outcome"].value_counts())

print("\nAverage Satisfaction by Condition:")
print(df.groupby("Condition")["Satisfaction"].mean())
