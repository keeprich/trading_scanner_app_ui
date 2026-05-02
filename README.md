# Trading Scanner App (V1)

A professional Flask web application for a trading scanner platform with user authentication, an animated marketing website, and an admin-controlled blog CMS backed by SQLite.

## V1 Highlights

- Flask app with modular blueprint architecture
- User registration and login with password hashing
- SQLite database with SQLAlchemy ORM
- Auth-protected trading dashboard
- Real-time scanner table using mock API data
- Professional multi-page website:
  - Home
  - About
  - Blog
  - Contact
- Admin dashboard for Blog CRUD operations:
  - Create posts
  - Read/list posts
  - Update posts
  - Delete posts
- Category filter and pagination on public blog

## Tech Stack

- Python 3.13
- Flask 3
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF / WTForms
- SQLite
- Bootstrap 5 + Bootstrap Icons

## Project Structure

- app/
  - __init__.py
  - models.py
  - forms.py
  - routes.py
  - templates/
    - base.html
    - home.html
    - about.html
    - blog.html
    - contact.html
    - dashboard.html
    - login.html
    - register.html
    - admin/
      - dashboard.html
      - blog_form.html
- instance/
  - trading_scanner.db
- requirements.txt
- run.py
- init_admin.py

## Local Setup

1. Clone the repo
2. Create virtual environment (if needed)
3. Install dependencies
4. Initialize admin + seed blog data
5. Run the Flask app

Example (PowerShell):

```powershell
cd d:\Agentic_AI_apps\trading_scanner_app
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
.\.venv\Scripts\python.exe init_admin.py
.\.venv\Scripts\python.exe run.py
```

or

```
d:/Agentic_AI_apps/trading_scanner_app/.venv/Scripts/python.exe run.py
```

App URL:

- http://localhost:5000

## Admin Access (Development Seed)

Created by init_admin.py:

- Email: admin@tradingscanner.com
- Password: SecurePass123

Admin pages:

- /admin
- /admin/blog/add
- /admin/blog/<id>/edit

## Key Routes

Public:

- /
- /about
- /blog
- /contact

Auth:

- /auth/register
- /auth/login
- /auth/logout

App:

- /dashboard (login required)
- /api/scanner (login required)

Admin (admin required):

- /admin
- /admin/blog/add
- /admin/blog/<id>/edit
- /admin/blog/<id>/delete

## Notes

- This version uses mock scanner data in /api/scanner.
- The database is SQLite and intended for development/testing in V1.
- Contact/About/Home content is template-based in V1; blog content is DB-managed via admin panel.

## V2 Direction: AI + OANDA Trade Move Prediction

Planned next phase:

- Integrate OANDA market/pricing endpoints
- Build data pipeline for candles, indicators, and features
- Train/evaluate prediction models for directional moves
- Add signal confidence scoring and risk controls
- Serve model inference via secure API endpoints
- Add model monitoring and performance analytics dashboard

## License

Internal project / private use unless you add an explicit license file.
