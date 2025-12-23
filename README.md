# Smart Resume Parser

Smart Resume Parser is a Django-based web application that extracts structured information from PDF and DOCX resumes using Natural Language Processing (NLP). The application automates resume screening by identifying key candidate details and presenting them in a structured, exportable format.

---

## 🚀 Features

- Upload resumes in **PDF** and **DOCX** formats
- Automatically extract:
  - Candidate Name
  - Email Address
  - Phone Number
  - Skills
  - Education
  - Work Experience
- Uses **spaCy NLP** and **Regex** for accurate information extraction
- Parsed data stored in structured **JSON format**
- Clean and responsive UI using **Bootstrap**
- Export parsed resumes as **JSON** or **CSV**
- Management command to generate and parse sample resumes
- Lightweight **SQLite** database for easy setup

---

## 🛠️ Technology Stack

| Layer | Technology |
|-----|-----------|
| Backend | Django 5 |
| NLP | spaCy |
| Document Parsing | PyMuPDF, python-docx |
| Frontend | HTML, Bootstrap 5 |
| Database | SQLite |
| Language | Python 3.11 |

---

## ⚠️ Python Version Compatibility

> **IMPORTANT:**  
spaCy and its dependencies do **not support Python 3.13 / 3.14 on Windows**.

✅ Use **Python 3.10 or Python 3.11**  
❌ Python 3.14 will fail during installation

---

## 📁 Project Structure
smart_resume_parser/
├── manage.py
├── requirements.txt
├── README.md
├── smart_resume_parser/
│ ├── settings.py
│ ├── urls.py
│ ├── wsgi.py
│ └── asgi.py
├── resumes/
│ ├── models.py
│ ├── views.py
│ ├── forms.py
│ ├── parser_utils.py
│ ├── admin.py
│ └── management/
│ └── commands/
│ └── generate_test_resumes.py
├── templates/
│ └── resumes/
│ ├── upload.html
│ ├── list.html
│ └── detail.html
├── static/
│ ├── css/
│ └── js/
└── media/


---

# ⚙️ Installation & Setup

 1️⃣ Clone or extract the project
`bash
 cd smart_resume_parser

2️⃣ Create virtual environment (Python 3.11)
py -3.11 -m venv venv


Activate:

Windows

venv\Scripts\activate


Linux / macOS

source venv/bin/activate

3️⃣ Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

4️⃣ Download spaCy language model
python -m spacy download en_core_web_sm

5️⃣ Run database migrations
python manage.py migrate

6️⃣ (Optional) Generate sample resumes
python manage.py generate_test_resumes

7️⃣ Run the development server
python manage.py runserver


Open browser:
👉 http://127.0.0.1:8000/

📤 Export Options

JSON: Export individual parsed resume

CSV: Export all parsed resumes at once

🧠 How Parsing Works

Regex for email and phone extraction

spaCy Named Entity Recognition (NER) for name detection

Skill lexicon matching for technical skills

Section-based heuristics for education and experience

Parsed output stored as structured JSON for flexibility

🔮 Future Enhancements

Resume ranking & skill matching

Authentication (Admin / Recruiter roles)

REST API using Django REST Framework

Background parsing using Celery

Support for multiple resume uploads

Resume scoring using ML models

🎓 Academic / Placement Use

This project is suitable for:

BTech / MCA Final Year Project

NLP mini project

Django portfolio project

Resume screening system prototype

👨‍💻 Author

Vaishnav R Nair
BTech – Computer Science and Engineering

📄 License

This project is for educational and academic use.


---

If you want, I can also:
- ✍️ Write **project abstract**
- 🧾 Prepare **SRS / documentation**
- 💼 Create **resume bullets**
- 📢 Draft a **LinkedIn post**
- 🎯 Prepare **viva questions & answers**

Just tell me what you need next 👍
