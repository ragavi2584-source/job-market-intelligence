import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(
    BASE_DIR, "dataset",
    "indian_tech_career_intelligence_2026.csv"
)

df = pd.read_csv(DATASET_PATH)

print("\n===== EXPERIENCE LEVEL ANALYSIS =====")

print("\nNumber of Jobs by Experience Level:")
print(df["experience_level"].value_counts())

print("\nAverage Salary by Experience Level:")

df["average_salary"] = (
    df["salary_minimum"] + df["salary_maximum"]
) / 2

salary_experience = df.groupby(
    "experience_level"
)["average_salary"].mean()

print(salary_experience)

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="experience_level"
)

plt.title("Job Count by Experience Level")
plt.xlabel("Experience Level")
plt.ylabel("Number of Jobs")
plt.xticks(rotation=15)
plt.tight_layout()

OUTPUT_PATH = os.path.join(
    BASE_DIR, "analysis",
    "experience_chart.png"
)

plt.savefig(OUTPUT_PATH)

print("\nChart saved:", OUTPUT_PATH)

plt.show()

print("\n===== EXPERIENCE ANALYSIS COMPLETED =====")
