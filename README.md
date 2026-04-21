# Smart Campus Issue Tracking System

A role-based campus maintenance and issue tracking web application with a static HTML/CSS/JS frontend, Flask REST API backend, and SQLite database.

## Project Structure

```text
Smart-Campus-Issue-Tracking-System/
â”œâ”€â”€ frontend/
â”‚   â”œâ”€â”€ index.html      # Landing page
â”‚   â”œâ”€â”€ login.html      # Role-based sign-in portal
â”‚   â”œâ”€â”€ user.html       # Student / Staff issue submission & history dashboard
â”‚   â”œâ”€â”€ staff.html      # Maintenance staff task queue & resolution proof upload
â”‚   â”œâ”€â”€ admin.html      # Administrator master records & assignment console
â”‚   â”œâ”€â”€ styles.css      # Shared stylesheet
â”‚   â””â”€â”€ script.js       # Client-side API & UI logic
â”œâ”€â”€ backend/
â”‚   â”œâ”€â”€ app.py          # Flask application, SQLAlchemy models, API & static routing
â”‚   â””â”€â”€ requirements.txt
â””â”€â”€ database/
    â””â”€â”€ smart_campus.db # SQLite database
```

## Setup & Run

1. Install backend dependencies (or activate your existing virtual environment):
   ```bash
   pip install -r backend/requirements.txt
   ```
2. Start the Flask server:
   ```bash
   python backend/app.py
   ```
3. Open `http://127.0.0.1:8000` in your browser.

