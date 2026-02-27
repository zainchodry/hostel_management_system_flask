# Hostel Management System (Flask)

A lightweight **hostel management application** built with **Flask**. It provides functionality to manage hostels, rooms, bookings, payments, and user authentication for administrators, staff, and students.

## 🚀 Features

- User authentication (registration, login, password reset)
- Role‑based dashboards (admin, staff, student)
- Create, edit and list hostels and rooms
- Room booking management for students
- Payment processing and fee records
- Simple, intuitive HTML templates powered by Jinja2

## 🛠️ Technologies

- Python 3.x
- Flask (Blueprints, WTForms, SQLAlchemy)
- SQLite (default) / any SQLAlchemy‑compatible database
- HTML/CSS with basic styling

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone hostel_management_system_flask.git
   cd hostel_management_system_flask
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # Linux/macOS
   # or venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   > If `requirements.txt` is not present yet, install manually:
   > `pip install flask flask-wtf flask-login flask-sqlalchemy`

4. **Configure environment variables**
   - Copy `config.py` as needed or set variables such as `SECRET_KEY`,
     `SQLALCHEMY_DATABASE_URI`, etc.
   - Optionally create an `.env` file and load it with `python-dotenv`.

5. **Initialize the database**
   ```bash
   flask shell
   >>> from app import db
   >>> db.create_all()
   >>> exit()
   ```

6. **Run the application**
   ```bash
   flask run
   ```

   Navigate to `http://127.0.0.1:5000` in your browser.

## 🖋️ Project Structure

```
config.py
run.py
app/
  ├── extensions.py        # Flask extension instances
  ├── forms/               # WTForms definitions
  ├── models/              # SQLAlchemy models
  ├── routes/              # Flask blueprints and view functions
  ├── templates/           # Jinja2 HTML templates
  └── ...
instance/                  # instance-specific settings (ignored)
static/                    # CSS, JavaScript, images
```

## ✨ Usage

- Register as an administrator or create user records directly via the shell.
- Log in and navigate to the appropriate dashboard based on your role.
- Use the navigation menus to add hostels, rooms, handle bookings, and record
  payments.

## 📄 License

This project is released under the MIT License. See `LICENSE` for details.

## 🎯 Contributions

Contributions, issues, and feature requests are welcome! Feel free to fork
this repository and submit a pull request.

