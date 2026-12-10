# StudentHub — Student Record Management System
Python Flask + SQLite mini project.

## Features
- Add, view, search, edit and delete student records.
- Unique roll number validation.
- Dashboard counts by academic year.
- Persistent SQLite database.

## Run in VS Code (Windows)
1. Extract ZIP and open `Student_Record_Management_System` in VS Code.
2. Terminal → New Terminal.
3. Run `python -m pip install -r requirements.txt`
4. Run `python app.py`
5. Open `http://127.0.0.1:5000`

If needed, use `py -m pip install -r requirements.txt` and `py app.py`.

## Demo
Name: Asha Patil; Roll No: BCA001; Course: BCA; Year: 1.
Use test contact details only. Roll numbers must be unique.

## Files
`app.py` Flask routes; `database.py` SQLite operations; `templates/index.html` interface; `static/style.css` styling; `PROJECT_REPORT.md` report; `INDEX.md` report index; `SETUP_HINDI_MARATHI.md` instructions.

Educational prototype only; no authentication or access control. Change the demo secret key before deployment.
