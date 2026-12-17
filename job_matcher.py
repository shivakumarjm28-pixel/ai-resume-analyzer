import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_roles(path="data/job_roles.csv"):
    return pd.read_csv(path)


def match_roles(text, found, roles):
    documents = [f"{r.description} {r.skills.replace('|', ' ')}" for r in roles.itertuples()]
    matrix = TfidfVectorizer(stop_words="english").fit_transform([text] + documents)
    similarity = cosine_similarity(matrix[0:1], matrix[1:])[0]
    results = []
    for row, sim in zip(roles.itertuples(), similarity):
        required = row.skills.split("|")
        matched = [s for s in required if s in found]
        score = 70 * len(matched) / len(required) + 30 * float(sim)
        results.append({
            "Role": row.role,
            "Score": round(score, 1),
            "Matched": matched,
            "Missing": [s for s in required if s not in found],
        })
    return sorted(results, key=lambda x: x["Score"], reverse=True)
