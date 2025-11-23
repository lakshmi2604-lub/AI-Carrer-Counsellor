# AI Career Counsellor (Flask + NLP)

A lightweight web app that recommends careers using:
- Free text skills (with auto-expansion, e.g., Python → NumPy, Pandas, Flask)
- 10 MCQs (personality / interests)
- Dataset-driven matching (skills + traits)

## 1) Prerequisites
- Python 3.10+ installed
- (Optional) Create a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

## 2) Install dependencies
```bash
pip install -r requirements.txt
```

## 3) Run the app
```bash
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## 4) How scoring works
- Extract base skills from free text (filter by known skills vocabulary).
- Expand skills using `data/skills.json` (e.g., "python" adds numpy, pandas, flask...).
- Map MCQ answers to traits via `data/mcq_scoring.json`.
- Each career in `data/career_mapping.csv` has required skills + preferred traits.
- Final score = `2 × matched_skills` + `1 × matched_traits`.

## 5) Customize
- Add more skills/expansions: edit `data/skills.json`.
- Add careers or skills required: edit `data/career_mapping.csv`.
- Add or change MCQs: edit `data/mcq_questions.json` and `data/mcq_scoring.json`.
- Update roadmaps: edit `data/career_roadmap.json`.

## 6) Notes
- NLTK data (stopwords/punkt) will auto-download on first run.
- All data files are local for easy demonstration.
- You can switch weights inside `app.py` (SKILL_WEIGHT / MCQ_WEIGHT).
