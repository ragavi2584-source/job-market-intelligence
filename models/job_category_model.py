import pandas as pd
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import Pipeline

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(
    BASE_DIR, "dataset",
    "indian_tech_career_intelligence_2026.csv"
)

df = pd.read_csv(DATASET_PATH)

print("\n===== JOB CATEGORY PREDICTION MODEL =====")

# Select useful text columns
df = df.dropna(subset=["job_title", "job_category"])

df["job_title"] = df["job_title"].astype(str)

X = df["job_title"]
y = df["job_category"]

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Build machine learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
print("\nTraining model...")
model.fit(X_train, y_train)
import joblib

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "job_category_model.pkl"
)

joblib.dump(model, MODEL_PATH)

print("\nModel saved:", MODEL_PATH)
# Test model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\n===== MODEL TRAINING COMPLETED =====")
