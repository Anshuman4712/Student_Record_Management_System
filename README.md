Student Management Record System

A web-based Student Management System built with Django. It allows an admin to manage student records (add, view, edit, delete, search) and lets students log in to view and edit their own profile.

Features
Admin Panel
Secure admin login
Add new student records (with photo upload)
View all students in a table
Edit existing student records
Delete student records
Search students by name
View student feedback submissions
Change admin password
Student Panel
Student login (separate from admin)
View personal dashboard
Edit profile details
Public Pages
Home page
About page
Contact page
Feedback form
Tech Stack
Backend: Django (Python)
Database: SQLite
Frontend: HTML, CSS, JavaScript (Django Templates)
Environment Management: python-dotenv
Project Structure
Student_record_management_system/
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── Student_Management_record_system/   # Django project (settings, urls)
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
└── student/                            # Django app
    ├── models.py
    ├── views.py
    ├── admin.py
    ├── migrations/
    └── templates/
Setup Instructions
1. Clone the repository
bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
2. Create and activate a virtual environment
bash
python -m venv .venv

Windows (PowerShell):

bash
.venv\Scripts\Activate.ps1

macOS/Linux:

bash
source .venv/bin/activate
3. Install dependencies
bash
pip install -r requirements.txt
4. Configure environment variables

Copy .env.example to a new file named .env and fill in your own values:

bash
cp .env.example .env

Generate a fresh secret key:

bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

Paste the generated key into .env:

SECRET_KEY=your-generated-secret-key
DEBUG=True
5. Apply migrations
bash
python manage.py migrate
6. Create a superuser (admin account)
bash
python manage.py createsuperuser
7. Run the development server
bash
python manage.py runserver

Visit http://127.0.0.1:8000/ in your browser.

Models

Student

Field	Type
name	CharField
email	CharField
username	CharField
password	CharField
college	CharField
city	CharField
jdate	CharField
tfee	CharField
pfee	CharField
lfee	CharField
phone	CharField
technology	CharField
img	FileField

Feedback

Field	Type
name	CharField
email	CharField
messege	CharField
Known Limitations

This project is a work in progress. A few areas still need fixes:

Some edit views (edit_stu, edit_profile) currently don't persist updates correctly.
Passwords are stored in plain text rather than hashed — not suitable for production use as-is.
Minor template typos (e.g. unclosed tags in a couple of HTML files)
