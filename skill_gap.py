import pandas as pd
import os

def skill_gap_analyzer(student_skills, target_role):

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "data", "roles.csv")

    df = pd.read_csv(file_path)   # ✅ fixed

    role_dict = {}
    for _, row in df.iterrows():
        role_dict[row["role"].strip().lower()] = [
            s.strip().lower() for s in row["skills"].split(";")
        ]

    target_role = target_role.strip().lower()
    student = set([s.strip().lower() for s in student_skills])

    if target_role not in role_dict:
        return [], ["Role not found in dataset"]

    required = set(role_dict[target_role])

    matched = required & student
    missing = required - student

    return list(matched), list(missing)
