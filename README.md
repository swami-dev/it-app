📦 IT Asset Management (Django Project)

A Django-based web application for managing IT assets.
This project uses Django, django-import-export, and python-decouple for configuration.

🚀 Features

User authentication (Django admin + custom users)

Asset management (CRUD operations)

Import/export functionality (via django-import-export)

Environment-based configuration (.env)

Ready for SQLite (dev) and PostgreSQL/MySQL (production)

🛠️ Setup Instructions
1. Clone the repository
git clone https://github.com/your-username/your-repo.git
cd your-repo

2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # On Linux / Mac
venv\Scripts\activate      # On Windows

3. Install dependencies
pip install -r requirements.txt

4. Create a .env file

In the project root (next to manage.py), create a .env file:

# Security
SECRET_KEY=your-secure-key-here
DEBUG=True

# Database (SQLite for development)
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# Hosts
ALLOWED_HOSTS=127.0.0.1,localhost


⚠️ In production, set DEBUG=False and use PostgreSQL/MySQL settings.

5. Run migrations
python manage.py migrate

6. Create a superuser
python manage.py createsuperuser

7. Run the development server
python manage.py runserver


Now open 👉 http://127.0.0.1:8000/admin in your browser.

📂 Project Structure
.
├── assets/          # Your Django app
├── itam/            # Project settings
├── media/           # User-uploaded files (ignored in git)
├── pdfs/            # Generated PDFs (ignored in git)
├── static/          # Collected static files (ignored in git)
├── venv/            # Virtual environment (ignored in git)
├── .env             # Environment variables (ignored in git)
├── .gitignore
├── manage.py
└── requirements.txt

📝 Requirements

See requirements.txt for all dependencies.
Key packages:

Django

django-import-export

python-decouple

Install them with:

pip install -r requirements.txt

🔒 Security Notes

Never commit .env or db.sqlite3 to GitHub.

Set DEBUG=False in production.

Use a strong SECRET_KEY.

## 📜 License
This project is licensed under the MIT License.  
It uses [Django](https://www.djangoproject.com/) which is licensed under the BSD 3-Clause License.
