import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Dataset path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "indian_tech_career_intelligence_2026.csv"
)

# Load dataset
df = pd.read_csv(DATASET_PATH)

# Extract skills
all_skills = []

for skills in df["skills_extracted"].dropna():
    skill_list = str(skills).replace("[", "").replace("]", "")
    skill_list = skill_list.replace("'", "").replace('"', "")
    
    for skill in skill_list.split(","):
        skill = skill.strip()
        if skill:
            all_skills.append(skill)

# Count skills
skill_counts = Counter(all_skills)

top_skills = pd.DataFrame(
    skill_counts.most_common(10),
    columns=["Skill", "Job Count"]
)

print("\n===== SKILL DEMAND ANALYSIS =====")

print("\nTop 10 Most Demanded Skills:")
print(top_skills.to_string(index=False))

# Calculate demand percentage
top_skills["Demand Percentage"] = (
    top_skills["Job Count"] / len(df)
) * 100

print("\nSkill Demand Percentage:")
print(
    top_skills[
        ["Skill", "Demand Percentage"]
    ].to_string(index=False)
)

# Create chart
plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_skills,
    x="Job Count",
    y="Skill"
)

plt.title("Top 10 Most Demanded Technical Skills")
plt.xlabel("Number of Job Postings")
plt.ylabel("Technical Skills")
plt.tight_layout()

# Save chart
OUTPUT_PATH = os.path.join(
    BASE_DIR,
    "analysis",
    "skill_demand_chart.png"
)

plt.savefig(OUTPUT_PATH)

print("\nChart saved:", OUTPUT_PATH)

plt.show()

print("\n===== SKILL ANALYSIS COMPLETED =====")
