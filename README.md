# Online Quiz & Certificate Management System

A Django-based web application for conducting online quizzes, storing student results, viewing result summaries, and verifying/previewing certificates.

## Features

- Simple login/entry page
- Two quiz categories: General Knowledge and Web Basics
- Automatic score calculation in the frontend
- Saves quiz results to a SQLite database through Django
- REST-style JSON endpoints for submitting and retrieving results
- Student-wise result lookup
- Result summary with total attempts and average score
- Certificate verification page
- Certificate preview page
- Responsive HTML interface

## Tech Stack

- Python
- Django
- SQLite
- HTML5
- CSS3
- JavaScript

## Project Structure

```text
.
├── manage.py
├── requirements.txt
├── mydjango/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── models.py
│   ├── app_urls.py
│   ├── asgi.py
│   ├── wsgi.py
│   └── migrations/
└── templates/
    ├── login.html
    ├── all.html
    ├── verification.html
    └── preview.html
```

## Run Locally

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd quiz-certificate-django
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Main Endpoints

| URL | Purpose |
|---|---|
| `/` | Login/entry page |
| `/home/` | Quiz dashboard |
| `/submit_result/` | Save quiz result |
| `/results/` | View all results as JSON |
| `/results/<student_name>/` | Find a student's results |
| `/summary/` | Total attempts and average score |
| `/verification/` | Certificate verification |
| `/preview/` | Certificate preview |

## Notes

- The SQLite database is intentionally not committed to GitHub. Running `python manage.py migrate` creates a fresh database.
- The development secret key in `settings.py` is only a fallback for local development. Use `DJANGO_SECRET_KEY` for a real deployment.
- This project is intended as a learning/portfolio project and should be further secured before production deployment.
