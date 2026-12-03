from urllib.parse import quote_plus
from extract import extract_text
from match import clean_text

SKILLS = [
    "python", "java", "c++", "javascript", "sql", "mysql", "postgresql",
    "mongodb", "html", "css", "react", "node js", "flask", "django",
    "fastapi", "rest api", "git", "github", "docker", "aws", "linux",
    "machine learning", "deep learning", "nlp", "computer vision",
    "pandas", "numpy", "scikit learn", "tensorflow", "pytorch", "keras",
    "opencv", "matplotlib", "seaborn", "data visualization",
    "data analysis", "statistics", "excel", "power bi", "tableau",
    "data structures", "algorithms", "spark", "hadoop",
]

def find_skills(text):
    text = " " + clean_text(text) + " "
    return [s for s in SKILLS if " " + s + " " in text]

def compare_skills(resume_text, job_text):
    resume_skills = set(find_skills(resume_text))
    job_skills = set(find_skills(job_text))
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    return matched, missing

def learn_link(skill):
    query = quote_plus(skill + " tutorial for beginners")
    return "https://www.youtube.com/results?search_query=" + query

if __name__ == "__main__":
    resume = extract_text("resume.pdf")
    job = """
    Looking for a Data Science intern with Python, SQL,
    machine learning, pandas, and data visualization skills.
    """
    matched, missing = compare_skills(resume, job)
    print("Matched skills:", matched)
    print("Missing skills:", missing)
    for skill in missing:
        print(skill, "->", learn_link(skill))