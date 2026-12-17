# AI Resume Analyzer and Job Recommendation System
Streamlit app that scores a PDF or DOCX resume against six job roles, shows skill gaps and a learning roadmap.

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Workflow
```mermaid
flowchart TD
A[Upload resume] --> B[Extract text] --> C[Clean text] --> D[Extract skills] --> E[Match roles] --> F[Top 3 roles] --> G[Skill gaps and roadmap]
```

## Score
70% required-skill coverage + 30% TF-IDF cosine similarity.
