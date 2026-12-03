import re
from extract import extract_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def match_score(resume_text, job_text):
    resume_clean = clean_text(resume_text)
    job_clean = clean_text(job_text)
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([resume_clean, job_clean])
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(score * 100, 2)

if __name__ == "__main__":
    resume = extract_text("resume.pdf")
    job = """
    Looking for a Data Science intern with Python, SQL,
    machine learning, pandas, and data visualization skills.
    """
    print("Match score:", match_score(resume, job), "%")