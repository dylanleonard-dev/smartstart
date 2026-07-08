# SmartStart

A Flask web application for browsing and following step-by-step home improvement and DIY projects — plus **SmartPlay**, a gamified build-challenge mode with progressive difficulty stages. Level Unlocks based on the amount of projects a user has complete. Additonally a shop feature not fully developed allowing for business to advertise on the application, generating income.

## Features
- User registration and login (Flask-Login)
- Browse projects by category, each with materials, tools, safety guidelines, and step-by-step instructions
- SmartPlay: multi-stage build challenges (Beginner → Intermediate) with guided parts and images
- User profile editing
- Search
- Shop

## Tech Stack
Python, Flask, Flask-SQLAlchemy, Flask-Migrate (Alembic), Flask-Login, Flask-WTF, SQLite, Jinja2, HTML/CSS

## Running Locally
```bash
python -m venv venv
source venv/Scripts/activate   # Windows Git Bash
pip install -r requirements.txt
flask db upgrade
python full_seed.py            # loads demo data
flask run
```

## Background
Built as a final-year university project for BSc Business Information Technology at Queen's University Belfast.