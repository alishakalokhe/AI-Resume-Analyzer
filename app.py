from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from PyPDF2 import PdfReader
from utils.predictor import model
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'resumes'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Extract text from PDF
def extract_text(pdf_path):

    text = ""

    reader = PdfReader(pdf_path)

    for page in reader.pages:
        text += page.extract_text()

    return text


@app.route('/', methods=['GET', 'POST'])
def index():

    score = None
    prediction = None
    missing_skills = []

    if request.method == 'POST':

        file = request.files['resume']

        jd = request.form['job_description']

        filepath = os.path.join(
            app.config['UPLOAD_FOLDER'],
            file.filename
        )

        file.save(filepath)

        # Extract resume text
        resume_text = extract_text(filepath)

        # ATS Score
        documents = [resume_text, jd]

        tfidf = TfidfVectorizer()

        matrix = tfidf.fit_transform(documents)

        similarity = cosine_similarity(
            matrix[0:1],
            matrix[1:2]
        )

        score = round(similarity[0][0] * 100, 2)

        # Resume Category Prediction
        prediction = model.predict([resume_text])[0]

        # Skill Matching
        skills = [
            "python",
            "sql",
            "machine learning",
            "tensorflow",
            "nlp",
            "deep learning",
            "flask",
            "data analysis"
        ]

        resume_lower = resume_text.lower()
        jd_lower = jd.lower()

        for skill in skills:

            if skill in jd_lower and skill not in resume_lower:
                missing_skills.append(skill)

    return render_template(
        'index.html',
        score=score,
        prediction=prediction,
        missing_skills=missing_skills
    )


if __name__ == '__main__':
    app.run(debug=True)