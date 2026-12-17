import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# Dataset path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "indian_tech_career_intelligence_2026.csv"
)

# Load dataset
df = pd.read_csv(DATASET_PATH)
print(df["salary_currency"].value_counts(dropna=False))

# Calculate average salary
df["average_salary"] = (
    df["salary_minimum"] + df["salary_maximum"]
) / 2

print("\n===== SALARY ANALYSIS =====")

print("\nOverall Average Salary:")
print(df["average_salary"].mean())

print("\nHighest Paying Job Roles:")
print(
    df.groupby("job_title")["average_salary"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

print("\nSalary by Experience Level:")
print(
    df.groupby("experience_level")["average_salary"]
    .mean()
    .sort_values(ascending=False)
)

# Create salary chart
plt.figure(figsize=(12, 6))

sns.barplot(
    data=df,
    x="experience_level",
    y="average_salary",
    estimator="mean"
)

plt.title("Average Salary by Experience Level")
plt.xlabel("Experience Level")
plt.ylabel("Average Salary")
plt.xticks(rotation=30)
plt.tight_layout()

# Save chart
OUTPUT_PATH = os.path.join(BASE_DIR, "analysis", "salary_chart.png")
plt.savefig(OUTPUT_PATH)

print("\nSalary chart saved:", OUTPUT_PATH)

plt.show()

print("\n===== SALARY ANALYSIS COMPLETED =====")
print("\nSalary Minimum:")
print(df["salary_minimum"].describe())

print("\nSalary Maximum:")
print(df["salary_maximum"].describe())
