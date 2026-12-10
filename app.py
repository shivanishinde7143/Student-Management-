from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, add_student, get_students, update_student, delete_student, get_stats

app = Flask(__name__)
app.secret_key = "student-record-demo-change-before-deployment"

@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    return render_template("index.html", students=get_students(query), stats=get_stats(), query=query)

@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    roll_no = request.form.get("roll_no", "").strip()
    course = request.form.get("course", "").strip()
    year = request.form.get("year", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    if not all([name, roll_no, course, year]):
        flash("Please fill all required fields.", "error")
        return redirect(url_for("index"))
    try:
        year_num = int(year)
        if not 1 <= year_num <= 6:
            raise ValueError
    except ValueError:
        flash("Year must be a number between 1 and 6.", "error")
        return redirect(url_for("index"))
    try:
        add_student(name, roll_no, course, year_num, email, phone)
        flash("Student record added successfully.", "success")
    except Exception as exc:
        if "UNIQUE constraint failed" in str(exc):
            flash("That roll number already exists. Please use a unique roll number.", "error")
        else:
            flash("Could not add the student record. Please check the entered details.", "error")
    return redirect(url_for("index"))

@app.route("/update/<int:student_id>", methods=["POST"])
def update(student_id):
    name = request.form.get("name", "").strip()
    course = request.form.get("course", "").strip()
    year = request.form.get("year", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    try:
        year_num = int(year)
        if not name or not course or not 1 <= year_num <= 6:
            raise ValueError
        update_student(student_id, name, course, year_num, email, phone)
        flash("Student record updated.", "success")
    except ValueError:
        flash("Enter a name, course, and year from 1 to 6.", "error")
    return redirect(url_for("index"))

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    delete_student(student_id)
    flash("Student record deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
