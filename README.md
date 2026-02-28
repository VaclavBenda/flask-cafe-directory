# Cafe Directory

Simple CRUD web app built with Flask for portfolio project.

## Features

- View cafes in a responsive table
- Add new cafes (Flask-WTF validation + CSRF)
- Delete cafes
- SQLite database (SQLAlchemy)

## Tech Stack

- Python
- Flask
- Flask-WTF
- Flask-SQLAlchemy
- Bootstrap 5

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Create a `.env` file:

```
SECRET_KEY="your-secret-key"
```

Run the application:

python main.py

Open in browser:
http://127.0.0.1:5000