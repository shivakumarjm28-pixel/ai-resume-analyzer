import re


def clean_text(text):
    text = text.lower()
    text = re.sub(r"\S+@\S+|https?://\S+|\+?\d[\d\s-]{8,}\d", " ", text)
    text = re.sub(r"\b(gender|age|religion|nationality|marital status|date of birth|dob|disability)\s*[:\-].*", " ", text)
    text = re.sub(r"[^a-z0-9+#./\- ]", " ", text)
    return re.sub(r"\s+", " ", text).strip()
