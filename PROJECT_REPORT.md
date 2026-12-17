# Project Report: AI Resume Analyzer and Job Recommendation System
## Objective
Help students see how well their resume matches job roles.
## Method
Text is extracted with pypdf and python-docx, cleaned with regular expressions, and matched against a controlled skill dictionary. Roles are ranked by 70% skill coverage and 30% TF-IDF cosine similarity.
## Responsible AI
Contact details and common personal-attribute lines are removed. Files are not stored. Scores are guidance only.
## Limitations
Keyword matching misses unlisted synonyms, scanned resumes are not read, and the role dataset is small.
## Future Work
Sentence Transformers, job description upload, PDF reports.
