# Job Portal

Welcome to the Job Portal, a web application built with Flask that allows users to manage job postings, applications, and user roles (admin, employer, jobseeker). This project provides a platform for jobseekers to find jobs, employers to post jobs, and admins to oversee the system.

## Table of Contents

- [Features](#features)
- [Working Principle](#working-principle)
- [Installation](#installation)
- [Running the Project](#running-the-project)
- [Usage](#usage)
- [File Structure](#file-structure)

## Features

- User authentication with roles (admin, employer, jobseeker).
- Admin dashboard with statistics and user management.
- Employers can post jobs and view applications.
- Jobseekers can browse jobs and apply for them.
- Responsive design using Bootstrap 5.
- Email notifications for registration.
- Customizable home page with a hero section and features.

## Working Principle

The Job Portal is a Flask-based web application that operates as follows:

- **Core Framework**: Built with Flask, a lightweight Python web framework, to handle HTTP requests and responses.
- **Database**: Uses Flask-SQLAlchemy with a SQLite database (`job_portal.db`) to store users, jobs, and applications. User passwords are securely hashed.
- **Authentication**: Flask-Login manages user sessions, ensuring only logged-in users access protected pages. Role-based decorators (`@admin_required`, `@employer_required`, `@jobseeker_required`) restrict access.
- **Routing**: Blueprints (`main`, `auth`, `admin`, `employer`, `jobseeker`) organize routes. For example, `/admin/manage_jobseekers` shows a list of jobseekers.
- **Templates**: Jinja2 renders HTML templates (e.g., `home.html`, `base.html`) dynamically, with Bootstrap for styling and custom CSS for enhancements.
- **Flow**:
  1. Start the app with `python run.py`.
  2. Visit `/` to see the home page.
  3. Log in or register to access role-specific features.
  4. Admins manage users, employers post jobs, jobseekers apply— all data is saved to the database.
  5. Log out to end the session.

The app uses a client-server model: your browser sends requests (e.g., `/login`), the server processes them (checking the database, rendering templates), and returns HTML responses.

## Installation

### Prerequisites

- **Python**: Version 3.12 (recommended).
- **Git** (optional, for cloning the repository).
- **Windows** (assumed based on your file path `C:\Users\paresht\`).

### Steps

1. **Clone the Repository** (if using Git):

   ```cmd
   git clone <your-repo-url>
   cd job_portal
   ```

   Or download the ZIP file and extract it to `C:\Users\paresht\Desktop\job_portal`.

2. **Set Up a Virtual Environment**:

   - Create a virtual environment:
     ```cmd
     python -m venv venv
     ```
   - Activate it:
     ```cmd
     venv\Scripts\activate.bat
     ```

3. **Install Dependencies**:

   - Ensure `requirements.txt` exists with the following content:
     ```
     flask==3.0.3
     flask-sqlalchemy==3.1.1
     flask-login==0.6.3
     flask-mail==0.9.1
     flask-wtf==1.2.1
     werkzeug==3.0.3
     bootstrap-flask==2.3.2
     email-validator==2.1.1
     python-dotenv==1.0.1
     jinja2==3.1.4
     ```
   - Install dependencies:
     ```cmd
     pip install --upgrade -r requirements.txt
     ```

4. **Configure Environment Variables**:

   - Create a `.env` file in the project root (`C:\Users\paresht\Desktop\job_portal\.env`) with:
     ```
     SECRET_KEY=your_random_secret_key_1234567890abcdef
     SQLALCHEMY_DATABASE_URI=sqlite:///job_portal.db
     MAIL_SERVER=smtp.gmail.com
     MAIL_PORT=587
     MAIL_USE_TLS=True
     MAIL_USERNAME=yourname@gmail.com
     MAIL_PASSWORD=your_app_password_16_chars
     MAIL_DEFAULT_SENDER=no-reply@jobportal.com
     ```
   - **Note**: For `MAIL_PASSWORD`, use an App Password if using Gmail (2FA enabled). For testing, use Mailtrap:
     ```
     MAIL_SERVER=smtp.mailtrap.io
     MAIL_PORT=2525
     MAIL_USERNAME=your_mailtrap_username
     MAIL_PASSWORD=your_mailtrap_password
     ```

5. **Initialize the Database**:
   - Open a Python shell:
     ```cmd
     python
     ```
   - Run the following commands:
     ```python
     from app import create_app, db
     from app.models import User, Role
     app = create_app()
     app.app_context().push()
     db.create_all()
     admin = User(username='admin', email='admin@example.com', role=Role.ADMIN)
     admin.set_password('Admin@123')
     db.session.add(admin)
     db.session.commit()
     exit()
     ```
   - This creates `job_portal.db` with an admin user.

## Running the Project

1. **Activate the Virtual Environment**:

   ```cmd
   venv\Scripts\activate.bat
   ```

2. **Clear Cache** (optional, if errors occur):

   ```cmd
   rmdir /s /q app\__pycache__ app\admin\__pycache__ app\auth\__pycache__ app\employer\__pycache__ app\jobseeker\__pycache__ app\main\__pycache__
   ```

3. **Start the Application**:

   ```cmd
   python run.py
   ```

   - The app runs at `http://127.0.0.1:5000/`.

4. **Access the Site**:
   - Open a browser and go to `http://127.0.0.1:5000/`.
   - Log in with `admin@example.com`/`Admin@123` to access admin features.

## Usage

- **Home Page**: Visit `/` to see the landing page with role-based buttons.
- **Admin**: Use `/admin/dashboard` for stats, `/admin/manage_jobseekers` to view jobseekers.
- **Employer**: Post a job at `/employer/post_job`, view applications at `/employer/view_applications`.
- **Jobseeker**: Browse jobs at `/jobseeker/browse_jobs`, apply via `/apply/<job_id>`.

## File Structure

```
job_portal/
├── app/
│   ├── __init__.py         # App configuration and blueprint registration
│   ├── models.py           # Database models (User, Job, Application)
│   ├── main/              # Main routes (home, favicon)
│   ├── auth/              # Authentication routes (login, register)
│   ├── admin/             # Admin routes (dashboard, manage users)
│   ├── employer/          # Employer routes (post job, view applications)
│   ├── jobseeker/         # Jobseeker routes (browse jobs, apply)
│   ├── templates/         # HTML templates (base.html, home.html, etc.)
│   └── static/            # CSS, JS, and images (custom.css, hero-bg.jpg)
├── run.py                 # Entry point to start the app
├── config.py              # Configuration settings
├── .env                   # Environment variables
├── requirements.txt       # Project dependencies
└── README.md              # This file
```
