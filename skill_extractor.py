import re

import pandas as pd


def load_skills(path="data/skill_dictionary.csv"):
    return pd.read_csv(path).fillna("")


def extract_skills(text, skills):
    found = {}
    for row in skills.itertuples():
        terms = [row.skill.lower()] + [a for a in row.aliases.split("|") if a]
        for term in terms:
            if re.search(rf"(?<![a-z0-9+#]){re.escape(term)}(?![a-z0-9+#])", text):
                found[row.skill] = row.category
                break
    return found
