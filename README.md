# Smart Campus Issue Tracking System

A role-based campus maintenance and issue tracking web application with a static HTML/CSS/JS frontend, Flask REST API backend, and SQLite database.

## Project Structure

```text
Smart-Campus-Issue-Tracking-System/
├── frontend/
│   ├── index.html      # Landing page
│   ├── login.html      # Role-based sign-in portal
│   ├── user.html       # Student / Staff issue submission & history dashboard
│   ├── staff.html      # Maintenance staff task queue & resolution proof upload
│   ├── admin.html      # Administrator master records & assignment console
│   ├── styles.css      # Shared stylesheet
│   └── script.js       # Client-side API & UI logic
├── backend/
│   ├── app.py          # Flask application, SQLAlchemy models, API & static routing
│   └── requirements.txt
└── database/
    └── smart_campus.db # SQLite database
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

## Seeded Demo Accounts

- **Student / User:** `student@campus.edu` / `user123` (role: `user`)
- **Admin:** `admin@campus.edu` / `admin123` (role: `admin`)
- **Staff (Rajesh):** `rajesh@campus.edu` / `staff123` (role: `staff`)
- **Staff (Priya):** `priya@campus.edu` / `staff123` (role: `staff`)
- **Staff (Arjun):** `arjun@campus.edu` / `staff123` (role: `staff`)
