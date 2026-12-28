# Django To-do (GitHub Actions practice)

## Run locally
    python -m venv venv
    source venv/bin/activate      # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

Open http://127.0.0.1:8000

## Try GitHub Actions
Create an empty repository on GitHub, then in this folder:

    git init
    git add .
    git commit -m "First commit"
    git branch -M main
    git remote add origin https://github.com/YOUR_NAME/YOUR_REPO.git
    git push -u origin main

Open the repository's **Actions** tab to watch the run.

## Exercises
1. Break a test in `tasks/tests.py`, push, and read the failed log.
2. Add Python 3.13 to the matrix in `.github/workflows/ci.yml`.
3. Open a pull request and see the checks appear on it.
