import pandas as pd
import os

BASE_DIR = os.path.dirname(__file__)

def internship_matcher(student_skills):
    file_path = os.path.join(BASE_DIR, "data", "internships.csv")

    df = pd.read_csv(file_path)

    student = set(student_skills)
    results = []

    for _, row in df.iterrows():
        required = set(str(row["skills"]).split(";"))

        if len(required) == 0:
            continue

        similarity = len(student & required) / len(required)

        if similarity >= 0.4:
            results.append({
                "company": row["company"],
                "role": row["role"],
                "match": round(similarity * 100, 2),
                "stipend": row.get("stipend", "N/A")
            })

    results = sorted(results, key=lambda x: x["match"], reverse=True)

    return results[:10]