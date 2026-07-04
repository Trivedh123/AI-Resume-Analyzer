from flask import Flask, render_template, request
import pdfplumber
from docx import Document
import re
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from skills import skills_list

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf", "docx"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER



def allowed_file(filename):
    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def extract_text_from_pdf(path):
    text = ""

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

    return text.lower()


def extract_doc_text(path):
    doc = Document(path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text.lower()


def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in skills_list:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(list(set(found_skills)))


def calculate_similarity(resume, jd):
    documents = [resume, jd]

    tfidf = TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2)
    )

    matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]

    return round(similarity * 100, 2)


def generate_suggestions(missing_skills, score):
    suggestions = []

    if score >= 85:
        suggestions.append(
            "Excellent match! Your resume aligns well with the job description."
        )

    if score < 85:
        suggestions.append(
            "Add more keywords from the job description."
        )

    if score < 70:
        suggestions.append(
            "Improve your resume by adding relevant projects and technical skills."
        )

    if "Git" in missing_skills:
        suggestions.append(
            "Mention Git/GitHub experience."
        )

    if "Docker" in missing_skills:
        suggestions.append(
            "Learning Docker will improve your backend profile."
        )

    if "AWS" in missing_skills:
        suggestions.append(
            "Consider adding AWS cloud skills."
        )

    if "SQL" in missing_skills:
        suggestions.append(
            "Database skills like SQL are commonly required."
        )

    if "Python" in missing_skills:
        suggestions.append(
            "Python is a highly demanded programming language."
        )

    return suggestions



@app.route("/", methods=["GET", "POST"])
def index():

    result = {}
    error = None

    if request.method == "POST":

        jd = request.form.get("job_description", "").strip()

        if not jd:
            return render_template(
                "index.html",
                error="Please paste a job description."
            )

        file = request.files.get("resume")

        if not file or file.filename == "":
            return render_template(
                "index.html",
                error="Please upload a PDF or DOCX resume."
            )

        if not allowed_file(file.filename):
            return render_template(
                "index.html",
                error="Only PDF and DOCX files are supported."
            )

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(filepath)

        try:

            if file.filename.lower().endswith(".pdf"):
                resume_text = extract_text_from_pdf(filepath)

            else:
                resume_text = extract_doc_text(filepath)

            resume_skills = extract_skills(resume_text)

            jd_skills = extract_skills(jd)

            matched_skills = sorted(
                list(set(resume_skills) & set(jd_skills))
            )

            missing_skills = sorted(
                list(set(jd_skills) - set(resume_skills))
            )

            if jd_skills:
                skill_match_score = round(
                    (len(matched_skills) / len(jd_skills)) * 100,
                    2
                )
            else:
                skill_match_score = 0

            text_similarity = calculate_similarity(
                resume_text,
                jd
            )

            final_score = round(
                (0.4 * text_similarity) +
                (0.6 * skill_match_score),
                2
            )

            suggestions = generate_suggestions(
                missing_skills,
                final_score
            )

            result = {
                "resume_skills": resume_skills,
                "jd_skills": jd_skills,
                "matched_skills": matched_skills,
                "missing_skills": missing_skills,
                "text_similarity": text_similarity,
                "skill_match_score": skill_match_score,
                "similarity_score": final_score,
                "suggestions": suggestions
            }

        finally:

            if os.path.exists(filepath):
                os.remove(filepath)

    return render_template(
        "index.html",
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)