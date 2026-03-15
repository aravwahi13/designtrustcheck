## TrustCheck – AI Based Fake Online Review Detection System

This repository contains the full project deliverables for the CSET210 DTI Milestone 1 and the end-to-end prototype implementation.

**Chosen domain:** Machine Learning / Natural Language Processing  
**Tech stack:** Python, Flask, scikit-learn, SQLite, HTML/CSS/JS

### What is included
- A student-style full report with literature review, architecture, algorithm, step-by-step implementation, tests, performance analysis, and future work.
- A working Flask web app with a simple dashboard UI for review analysis.
- A basic ML pipeline (TF-IDF + Logistic Regression) that is easy to explain and reproduce.
- Unit tests for text preprocessing and API response format.
- Presentation assets: PPT outline, demo script, and viva Q&A.

### Quick start
**Python version note:** scikit-learn does not yet support Python 3.14.  
Please use Python 3.11 or 3.12 for this project.

1. Create and activate a virtual environment:
```
python -m venv .venv
source .venv/bin/activate
```
2. Install dependencies:
```
pip install -r backend/requirements.txt
```
3. Initialize the local database and seed example data:
```
python backend/seed.py
```
4. Train the model (uses the small demo dataset):
```
python backend/model/train.py
```
5. Run the app:
```
python backend/app.py
```
6. Open in browser:
```
http://127.0.0.1:5000
```

### Project structure
```
backend/
  app.py
  config.py
  db.py
  schema.sql
  seed.py
  model/
  data/
  templates/
  static/
  tests/
report/
presentation/
```

### Notes
- The dataset in `backend/data/sample_reviews.csv` is a tiny demo set for reproducibility in evaluation.
- You can later replace it with larger datasets (Yelp or Amazon reviews) as discussed in the report.
