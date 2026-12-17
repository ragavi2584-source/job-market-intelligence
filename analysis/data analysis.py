import pandas as pd
import os

# Project dataset path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "indian_tech_career_intelligence_2026.csv"
)

# Load dataset
df = pd.read_csv(DATASET_PATH)

# Display basic information
print("\n===== JOB MARKET INTELLIGENCE =====")

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Job Records:")
print(df.head())

print("\nColumn Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nJob Categories:")
print(df["job_category"].value_counts().head(10))

print("\nTop 10 Job Locations:")
print(df["location_city"].value_counts().head(10))

print("\n===== ANALYSIS COMPLETED =====")
