📊 Job Market Intelligence & Skill Demand Predictor

An interactive Data Science and Machine Learning project that analyzes job market data to discover in-demand skills, salary patterns, job trends, and job categories.

🚀 Live Demo

"Open Live Dashboard" (https://job-market-intelligence-vhepjkjhy7bwczt8ng29gv.streamlit.app/)

📌 Project Overview

This project analyzes 100,000 job records to explore the technology job market. It provides insights into:

- Most demanded technical skills
- Salary patterns across experience levels
- Job distribution by category and location
- Remote, hybrid, and on-site work trends
- Monthly job posting trends

It also uses Machine Learning to predict job categories based on job titles.

🎯 Key Features

- Job Market Data Analysis
- Salary Analysis
- Skill Demand Analysis
- Job Trend Analysis
- Experience Level Analysis
- Work Mode Analysis
- Job Category Prediction
- Interactive Dashboard with Filters

🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

🤖 Machine Learning

- Algorithm: Logistic Regression
- Feature Extraction: TF-IDF
- Input: Job Title
- Output: Predicted Job Category

📂 Project Structure

job_market_intelligence/
│
├── analysis/
│   ├── data_analysis.py
│   ├── salary_analysis.py
│   ├── skill_analysis.py
│   ├── trend_analysis.py
│   ├── experience_analysis.py
│   └── workmode_analysis.py
│
├── models/
│   ├── job_category_model.py
│   ├── job_category_model.pkl
│   └── test_prediction.py
│
├── dashboard/
│   └── app.py
│
├── main.py
├── requirements.txt
└── README.md

📊 Dataset

- Records: 100,000
- Features: 33
- Currency: INR
- Source: Hugging Face

"View Dataset" (https://huggingface.co/datasets/Uzaib52/indian-tech-career-intelligence-2026)

⚙️ Run Locally

Install dependencies:

pip install -r requirements.txt

Run the dashboard:

streamlit run dashboard/app.py

⚠️ Disclaimer

This project uses a static dataset for educational and analytical purposes. Results reflect the supplied dataset and should not be interpreted as live job market statistics or guaranteed future predictions.

👩‍💻 Author

B.Tech Information Technology Student

GitHub: "ragavi2584-source" (https://github.com/ragavi2584-source)
