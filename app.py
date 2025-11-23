import json
from flask import Flask, request, render_template

app = Flask(__name__)

# ---------------- Load skills.json ----------------
with open("skills.json") as f:
    SKILL_EXPANSIONS = json.load(f)

# ---------------- Sample MCQs ----------------
MCQ_QUESTIONS = [
    {"id": 1, "question": "Do you enjoy problem-solving?", "options": ["Yes", "No"]},
    {"id": 2, "question": "Do you like working with data?", "options": ["Yes", "No"]},
    {"id": 3, "question": "Are you creative?", "options": ["Yes", "No"]}
]

# ---------------- Sample Roadmap ----------------
CAREER_ROADMAP = {
    "Data Scientist": ["Learn Python", "Master Pandas/Numpy", "Study Machine Learning", "Do Kaggle projects"],
    "Web Developer": ["Learn HTML, CSS, JS", "Practice with React/Node.js", "Build personal projects", "Contribute to open source"]
}

# ---------------- Skill helpers ----------------
def extract_base_skills(text):
    """
    Split user input into base skills (lowercased).
    Example: "Python, HTML" → ["python", "html"]
    """
    tokens = [w.strip().lower() for w in text.split(",") if w.strip()]
    return tokens

def expand_skills(base_skills):
    """
    Expand base skills using skills.json mappings.
    Example: ["python"] → ["python", "numpy", "pandas", "flask", "django"]
    """
    expanded = set(base_skills)
    for skill in base_skills:
        if skill in SKILL_EXPANSIONS:
            expanded.update([s.lower() for s in SKILL_EXPANSIONS[skill]])
    return list(expanded)

# ---------------- Dummy scoring logic ----------------
def score_careers(expanded_skills, mcq_answers):
    results = []

    # Example career 1
    career1 = {
        "career": "Data Scientist",
        "skill_score": sum(1 for s in ["python", "machine learning", "pandas"] if s in expanded_skills),
        "mcq_score": 1 if mcq_answers.get("q2") == "Yes" else 0,
        "matched_skills": [s for s in ["python", "machine learning", "pandas"] if s in expanded_skills],
        "matched_traits": ["Analytical"] if mcq_answers.get("q1") == "Yes" else []
    }
    career1["total_score"] = career1["skill_score"] + career1["mcq_score"]
    results.append(career1)

    # Example career 2
    career2 = {
        "career": "Web Developer",
        "skill_score": sum(1 for s in ["html", "css", "javascript"] if s in expanded_skills),
        "mcq_score": 1 if mcq_answers.get("q3") == "Yes" else 0,
        "matched_skills": [s for s in ["html", "css", "javascript"] if s in expanded_skills],
        "matched_traits": ["Creative"] if mcq_answers.get("q3") == "Yes" else []
    }
    career2["total_score"] = career2["skill_score"] + career2["mcq_score"]
    results.append(career2)

    # Sort careers by score
    ranked = sorted(results, key=lambda x: x["total_score"], reverse=True)

    # Gather chosen traits from MCQs
    chosen_traits = [trait for r in ranked for trait in r["matched_traits"]]

    return ranked, chosen_traits

# ---------------- Routes ----------------
@app.route("/")
def index():
    return render_template("index.html", mcqs=MCQ_QUESTIONS)

@app.route("/predict", methods=["POST"])
def predict():
    free_text = request.form.get("skills", "").strip()
    
    # Extract + expand skills
    base = extract_base_skills(free_text)
    expanded = expand_skills(base)

    # Collect MCQ answers
    mcq_answers = {}
    for q in MCQ_QUESTIONS:
        qid = str(q["id"])
        mcq_answers[f"q{qid}"] = request.form.get(f"q{qid}")

    # Score careers
    ranked, chosen_traits = score_careers(expanded, mcq_answers)

    # Attach roadmap for top careers
    for r in ranked:
        r["roadmap"] = CAREER_ROADMAP.get(r["career"], [])

    # Final render
    return render_template(
        "result.html",
        free_text=free_text,
        base_skills=base,
        expanded_skills=expanded,
        chosen_traits=chosen_traits,
        ranked=ranked[:5]  # top 5 careers
    )

if __name__ == "__main__":
    app.run(debug=True)
