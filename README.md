# Job Market Intelligence & Skill Demand Predictor

## Project Overview
Job Market Intelligence & Skill Demand Predictor is a Data Science and Machine Learning project that analyzes job market data to identify in-demand skills, salary patterns, job categories, experience levels, and work modes.

It also includes a Machine Learning model that predicts job categories based on job titles.

## Live Demo

Try the live application:
https://job-market-intelligence-vhepjkjhy7bwczt8ng29gv.streamlit.app/
## Objectives
- Analyze job market trends.
- Identify the most demanded technical skills.
- Study salary patterns across experience levels.
- Analyze job opportunities by location and work mode.
- Predict job categories using Machine Learning.
- Display insights through an interactive dashboard.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Dataset
- 100,000 job records
- 33 columns
- Dataset source: Hugging Face
- Currency: INR

Dataset: https://huggingface.co/datasets/Uzaib52/indian-tech-career-intelligence-2026

## Project Modules
1. Data Analysis
2. Salary Analysis
3. Skill Demand Analysis
4. Job Trend Analysis
5. Experience Level Analysis
6. Work Mode Analysis
7. Job Category Prediction
8. Interactive Streamlit Dashboard

## Machine Learning
- Algorithm: Logistic Regression
- Feature Extraction: TF-IDF
- Target: Job Category
- Input: Job Title

## How to Run

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

## Project Structure

```text
job_market_intelligence/
│
├── dataset/
├── analysis/
├── models/
├── dashboard/
│   └── app.py
├── main.py
└── README.md
```

## Disclaimer
This project uses a static dataset for educational and analytical purposes. Results reflect the supplied dataset and should not be interpreted as live job market statistics or guaranteed future predictions.

## Author
B.Tech Information Technology Student
