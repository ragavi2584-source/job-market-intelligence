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

print("\n===== WORK MODE ANALYSIS =====")

print("\nJobs by Work Mode:")
print(df["work_mode"].value_counts())

work_mode_counts = df["work_mode"].value_counts()

plt.figure(figsize=(8, 5))

sns.barplot(
    x=work_mode_counts.index,
    y=work_mode_counts.values
)

plt.title("Job Distribution by Work Mode")
plt.xlabel("Work Mode")
plt.ylabel("Number of Jobs")
plt.xticks(rotation=15)
plt.tight_layout()

OUTPUT_PATH = os.path.join(
    BASE_DIR, "analysis",
    "workmode_chart.png"
)

plt.savefig(OUTPUT_PATH)

print("\nChart saved:", OUTPUT_PATH)

plt.show()

print("\n===== WORK MODE ANALYSIS COMPLETED =====")
