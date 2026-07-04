# 🤖 AI Resume Analyzer

> An intelligent Resume Analyzer built with **Flask**, **Python**, and **Machine Learning** that compares resumes against job descriptions, calculates a Resume Match Score, identifies missing skills, and provides personalized improvement suggestions.

<p align="center">
![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?logo=bootstrap)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)
</p>

---

## 📌 Overview
Recruiters receive hundreds of resumes for every job opening. This project helps job seekers evaluate how well their resume matches a specific Job Description (JD) using Natural Language Processing (NLP) techniques.

The application extracts text from PDF and DOCX resumes, identifies technical skills, compares them against the job description, calculates a Resume Match Score, and highlights missing skills with personalized recommendations.
---
## 🚀 Features

- 📄 Upload PDF and DOCX resumes
- 📝 Paste any Job Description
- 🧠 Automatic Resume Skill Extraction
- 🎯 Resume Match Score Calculation
- 📊 TF-IDF Based Text Similarity
- 💼 Skill Match Percentage
- ✅ Matched Skills Detection
- ❌ Missing Skills Detection
- 💡 Resume Improvement Suggestions
- 🎨 Modern Responsive Bootstrap UI
- 🔒 Automatic Cleanup of Uploaded Files
---
## 🛠️ Tech Stack
### Backend
- Python
- Flask
- Scikit-learn
- pdfplumber
- python-docx
### Frontend
- HTML5
- CSS3
- Bootstrap 5
- Bootstrap Icons
### Machine Learning / NLP
- TF-IDF Vectorizer
- Cosine Similarity
- Regular Expression Based Skill Extraction
---
## ⚙️ Project Structure
```
resume-analyzer/
│
├── app.py
├── skills.py
├── requirements.txt
├── README.md
│
├── uploads/
│
├── templates/
│   └── index.html
│
└── static/
     └── style.css
```
---
## 📊 Workflow

```
Resume (PDF/DOCX)
        │
        ▼
Resume Text Extraction
        │
        ▼
Skill Extraction
        │
        ▼
Job Description Analysis
        │
        ▼
TF-IDF Text Similarity
        │
        ▼
Skill Matching
        │
        ▼
Resume Match Score
        │
        ▼
Suggestions & Skill Gap Report
```
---
## 🧠 Resume Match Formula
The Resume Match Score is calculated using:
```
Final Score =
40% × Text Similarity
+
60% × Skill Match Percentage
```
Where:
- **Text Similarity** → TF-IDF + Cosine Similarity
- **Skill Match** → Percentage of JD skills found in the resume
---
## 📦 Installation
### Clone Repository
```bash
git clone https://github.com/Trivedh123/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```
---
### Create Virtual Environment
Windows
```bash
python -m venv .venv
.venv\Scripts\activate
```
Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
```
---
### Install Dependencies
```bash
pip install -r requirements.txt
```
---
### Run the Application
```bash
python app.py
```
Open your browser
```
http://127.0.0.1:5000
```
---
## 📈 Example Output
```
Resume Match Score : 82%
Text Similarity : 67%
Skill Match : 91%
Matched Skills
✔ Python
✔ Flask
✔ Git
✔ SQL
Missing Skills
✘ Docker
✘ AWS
✘ Kubernetes
Suggestions
✔ Learn Docker
✔ Add REST API Projects
✔ Mention GitHub Projects
```
---
## 📚 Libraries Used
- Flask
- pdfplumber
- python-docx
- scikit-learn
- re
- os
---
## 🎯 Future Enhancements
- 📊 Interactive Charts (Chart.js)
- 📄 Download Analysis Report (PDF)
- 📧 Resume Parsing (Email, Phone, LinkedIn)
- 🤖 AI Resume Feedback using LLMs
- 🎯 ATS Score Gauge
- 🌐 Online Deployment
- 📈 Resume Ranking
- 🧩 Multiple Resume Comparison
---
## 💡 Learning Outcomes
This project demonstrates knowledge of:
- Flask Web Development
- Machine Learning Fundamentals
- Natural Language Processing
- Text Similarity Algorithms
- TF-IDF Vectorization
- Cosine Similarity
- File Handling
- Regular Expressions
- Frontend Development
- Git & GitHub
---
## 🤝 Contributing
Contributions are welcome.

1. Fork the repository
2. Create a new branch
```bash
git checkout -b feature-name
```
3. Commit changes
```bash
git commit -m "Added feature"
```
4. Push
```bash
git push origin feature-name
```
5. Open a Pull Request
---
## ⭐ Support
If you found this project helpful, please consider giving it a ⭐ on GitHub.
---
## 👨‍💻 Author
**Kalluri Trivedh Sri Satya Sai**
- GitHub: https://github.com/Trivedh123
- LinkedIn: https://www.linkedin.com/in/trivedh-sri-satya-sai-kalluri-35a889281/
---
## 📄 License
This project is licensed under the MIT License.
---
<p align="center">
Made with ❤️ using Flask & Python
</p>