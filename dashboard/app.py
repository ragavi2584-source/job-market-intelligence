import streamlit as st
import pandas as pd
import os
import joblib
from collections import Counter

st.set_page_config(
    page_title="Job Market Intelligence",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_URL = (
    "https://huggingface.co/datasets/"
    "Uzaib52/indian-tech-career-intelligence-2026/"
    "resolve/main/indian_tech_career_intelligence_2026.csv"
)

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "job_category_model.pkl"
)

@st.cache_data
def load_data():
    return pd.read_csv(DATASET_URL)

try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset loading failed: {e}")
    st.stop()

st.sidebar.header("🔍 Job Filters")

selected_city = st.sidebar.multiselect(
    "Select City",
    options=sorted(df["location_city"].dropna().unique())
)

selected_category = st.sidebar.multiselect(
    "Select Job Category",
    options=sorted(df["job_category"].dropna().unique())
)

selected_mode = st.sidebar.multiselect(
    "Select Work Mode",
    options=sorted(df["work_mode"].dropna().unique())
)

filtered_df = df.copy()

if selected_city:
    filtered_df = filtered_df[
        filtered_df["location_city"].isin(selected_city)
    ]

if selected_category:
    filtered_df = filtered_df[
        filtered_df["job_category"].isin(selected_category)
    ]

if selected_mode:
    filtered_df = filtered_df[
        filtered_df["work_mode"].isin(selected_mode)
    ]

df = filtered_df

st.title("📊 Job Market Intelligence & Skill Demand Predictor")
st.write("Explore job market trends, salaries, skills and job predictions.")

col1, col2, col3 = st.columns(3)

col1.metric("Total Job Records", f"{len(df):,}")
col2.metric("Job Categories", df["job_category"].nunique())
col3.metric("Work Modes", df["work_mode"].nunique())

st.divider()

st.subheader("📌 Job Distribution by Category")
st.bar_chart(df["job_category"].value_counts())

st.subheader("🏢 Jobs by Work Mode")
st.bar_chart(df["work_mode"].value_counts())

st.subheader("💰 Average Salary by Experience Level")

df["average_salary"] = (
    df["salary_minimum"] + df["salary_maximum"]
) / 2

salary_data = df.groupby(
    "experience_level"
)["average_salary"].mean()

st.bar_chart(salary_data)

st.divider()
st.subheader("🔥 Top 10 In-Demand Skills")

skill_counter = Counter()

for skills in df["skills_extracted"].dropna():
    skill_list = str(skills).replace("[", "").replace("]", "")
    skill_list = skill_list.replace("'", "").replace('"', "")

    for skill in skill_list.split(","):
        skill = skill.strip()
        if skill:
            skill_counter[skill] += 1

top_skills = pd.DataFrame(
    skill_counter.most_common(10),
    columns=["Skill", "Count"]
)

if not top_skills.empty:
    st.bar_chart(top_skills.set_index("Skill"))
else:
    st.info("No skill data available.")

st.divider()
st.subheader("📈 Monthly Job Posting Trends")

df["posted_date"] = pd.to_datetime(
    df["posted_date"], errors="coerce"
)

trend_data = df.dropna(subset=["posted_date"]).copy()
trend_data["Month"] = (
    trend_data["posted_date"].dt.to_period("M").astype(str)
)

monthly_jobs = trend_data.groupby("Month").size()

if not monthly_jobs.empty:
    st.line_chart(monthly_jobs)
else:
    st.info("No valid posting dates available.")

st.divider()
st.subheader("🤖 Job Category Prediction")

job_title = st.text_input(
    "Enter a job title",
    placeholder="Example: Machine Learning Engineer"
)

if st.button("Predict Category"):
    if job_title.strip():
        if os.path.exists(MODEL_PATH):
            model = joblib.load(MODEL_PATH)
            prediction = model.predict([job_title])
            st.success(f"Predicted Category: {prediction[0]}")
        else:
            st.error("Model file not found in the models folder.")
    else:
        st.warning("Please enter a job title.")

st.caption("Job Market Intelligence Project")
