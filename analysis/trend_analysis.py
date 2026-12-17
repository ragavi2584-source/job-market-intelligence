import pandas as pd
import os
import matplotlib.pyplot as plt

# Dataset path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "indian_tech_career_intelligence_2026.csv"
)

# Load dataset
df = pd.read_csv(DATASET_PATH)

# Convert posted_date into datetime
df["posted_date"] = pd.to_datetime(
    df["posted_date"],
    errors="coerce"
)

# Remove invalid dates
df = df.dropna(subset=["posted_date"])

# Extract month and year
df["month_year"] = df["posted_date"].dt.to_period("M").astype(str)

# Count job postings month-wise
monthly_jobs = (
    df.groupby("month_year")
    .size()
    .reset_index(name="job_count")
)

print("\n===== JOB TREND ANALYSIS =====")

print("\nMonthly Job Postings:")
print(monthly_jobs.to_string(index=False))

# Find highest hiring month
if not monthly_jobs.empty:
    highest_month = monthly_jobs.loc[
        monthly_jobs["job_count"].idxmax()
    ]

    print("\nHighest Job Posting Month:")
    print(highest_month["month_year"])

    print("Number of Jobs:")
    print(highest_month["job_count"])

# Create trend chart
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_jobs["month_year"],
    monthly_jobs["job_count"],
    marker="o"
)

plt.title("Monthly Job Posting Trends")
plt.xlabel("Month and Year")
plt.ylabel("Number of Job Postings")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

# Save chart
OUTPUT_PATH = os.path.join(
    BASE_DIR,
    "analysis",
    "job_trend_chart.png"
)

plt.savefig(OUTPUT_PATH)

print("\nChart saved:", OUTPUT_PATH)

plt.show()

print("\n===== TREND ANALYSIS COMPLETED =====")
