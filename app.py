from flask import Flask, render_template, request
from extract import extract_text
from match import match_score
from skills import compare_skills, learn_link

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        pdf_file = request.files["resume"]
        job_text = request.form["job"]
        resume_text = extract_text(pdf_file)
        score = match_score(resume_text, job_text)
        matched, missing = compare_skills(resume_text, job_text)
        learn = [{"skill": s, "link": learn_link(s)} for s in missing]
        result = {
            "score": score,
            "matched": matched,
            "missing": missing,
            "learn": learn,
        }
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)