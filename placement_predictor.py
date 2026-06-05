import pandas as pd
from sklearn.linear_model import LogisticRegression
import os

BASE_DIR = os.path.dirname(__file__)

def train_model():
    file_path = os.path.join(BASE_DIR, "data", "placement_data_1000.csv")

    df = pd.read_csv(file_path)

    # adjust column names if needed
    X = df[["skills_count", "cgpa", "projects"]]
    y = df["placed"]

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    return model

model = train_model()

def predict_placement(skills_count, cgpa, projects):
    prob = model.predict_proba([[skills_count, cgpa, projects]])[0][1]
    return round(prob * 100, 2)