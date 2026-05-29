# AI Resume Analyzer using NLP & Machine Learning

## Overview

AI Resume Analyzer is an intelligent ATS (Applicant Tracking System) based web application developed using Python, Flask, NLP, and Machine Learning.

The system allows users to upload resumes in PDF format and compare them with job descriptions to calculate ATS match scores, predict resume categories, and identify missing skills required for a job role.

This project demonstrates practical implementation of:

* Natural Language Processing (NLP)
* Resume Screening Automation
* Machine Learning Classification
* Text Similarity Analysis
* Flask Web Development

---

# Features

* Upload Resume PDF
* Extract Resume Text using PyPDF2
* ATS Match Score Calculation
* Resume Category Prediction
* Missing Skill Detection
* NLP-based Text Vectorization
* Machine Learning Integration
* Interactive Web Interface

---

# Technologies Used

## Backend

* Python
* Flask

## Machine Learning & NLP

* scikit-learn
* TF-IDF Vectorization
* Naive Bayes Classifier
* Cosine Similarity

## Data Processing

* pandas
* numpy

## PDF Processing

* PyPDF2

## Frontend

* HTML
* CSS
* Bootstrap

---

# Project Architecture

```bash
User Uploads Resume PDF
        ↓
Text Extraction using PyPDF2
        ↓
Resume Text Preprocessing
        ↓
TF-IDF Vectorization
        ↓
Cosine Similarity for ATS Score
        ↓
Machine Learning Model Prediction
        ↓
Missing Skill Analysis
        ↓
Results Displayed on Web Interface
```

---

# Folder Structure

```bash
resume-analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── datasets/
│   └── Resume.csv
│
├── resumes/
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── utils/
│   └── predictor.py
│
└── venv/
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/alishakalokhe/AI-Resume-Analyzer.git
```

## Open Project Folder

```bash
cd AI-Resume-Analyzer
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Project

```bash
python app.py
```

Open Browser:

```bash
http://127.0.0.1:5000
```

---

# Machine Learning Model

The project uses:

* TF-IDF Vectorizer for feature extraction
* Multinomial Naive Bayes for classification

The ML model is trained on a resume dataset containing multiple resume categories.

---

# ATS Score Calculation

ATS score is calculated using:

* TF-IDF text vectorization
* Cosine similarity between:

  * Resume text
  * Job description

Higher similarity indicates better job-role matching.

---

# Future Improvements

* LLM Integration (OpenAI/Gemini)
* Resume Ranking System
* AI Resume Suggestions
* User Authentication
* Dashboard Analytics
* Cloud Deployment
* Advanced NLP preprocessing
* Multiple Resume Comparison

# Learning Outcomes

Through this project, I learned:

* NLP fundamentals
* Machine Learning pipelines
* Text preprocessing
* Flask backend integration
* PDF text extraction
* Resume screening automation
* Git & GitHub workflow

---

# Author

Alisha Kalokhe

---

# License

This project is developed for educational and internship portfolio purposes.
