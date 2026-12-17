import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "job_category_model.pkl"
)

model = joblib.load(MODEL_PATH)

print("===== JOB CATEGORY PREDICTION =====")

job_title = input("Enter a job title: ")

prediction = model.predict([job_title])

print("\nPredicted Job Category:")
print(prediction[0])
