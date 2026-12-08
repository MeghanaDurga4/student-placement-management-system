from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/applications")
def applications():

    search = request.args.get("search", "")
    status = request.args.get("status", "")

    connection = sqlite3.connect("placement.db")
    cursor = connection.cursor()

    query = "SELECT * FROM applications WHERE 1=1"
    parameters = []

    if search:
        query += " AND company LIKE ?"
        parameters.append("%" + search + "%")

    if status:
        query += " AND status = ?"
        parameters.append(status)

    cursor.execute(query, parameters)

    applications = cursor.fetchall()

    connection.close()

    return render_template(
        "applications.html",
        applications=applications
    )

@app.route("/dashboard")
def dashboard():

    connection = sqlite3.connect("placement.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM applications")
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM applications
        WHERE status = 'Applied'
    """)
    applied = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM applications
        WHERE status = 'Interview'
    """)
    interview = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM applications
        WHERE status = 'Selected'
    """)
    selected = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM applications
        WHERE status = 'Rejected'
    """)
    rejected = cursor.fetchone()[0]

    connection.close()

    return render_template(
        "dashboard.html",
        total=total,
        applied=applied,
        interview=interview,
        selected=selected,
        rejected=rejected
    )


@app.route("/update/<int:id>", methods=["GET", "POST"])
def update_application(id):

    if request.method == "POST":

        status = request.form["status"]

        allowed_statuses = [
            "Applied",
            "Interview",
            "Selected",
            "Rejected"
        ]

        if status not in allowed_statuses:
            return "Invalid status!"

        connection = sqlite3.connect("placement.db")
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE applications
            SET status = ?
            WHERE id = ?
        """, (status, id))

        connection.commit()
        connection.close()

        return "Application updated successfully!"

    return render_template("update_application.html")
@app.route("/delete/<int:id>")
def delete_application(id):

    connection = sqlite3.connect("placement.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (id,)
    )

    connection.commit()
    connection.close()

    return "Application deleted successfully!"


@app.route("/add", methods=["GET", "POST"])
def add_application():

    if request.method == "POST":

        company = request.form["company"].strip()
        role = request.form["role"].strip()
        company = request.form["company"].strip()
        role = request.form["role"].strip()
        status = request.form["status"]

        if not company or not role:
            return "Company and Role are required!"

        allowed_statuses = ["Applied", "Interview", "Selected", "Rejected"]

        if status not in allowed_statuses:
            return "Invalid status!"

        connection = sqlite3.connect("placement.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO applications (company, role, status)
            VALUES (?, ?, ?)
        """, (company, role, status))

        connection.commit()
        connection.close()

        return "Application added successfully!"

    return render_template("add_application.html")

if __name__ == "__main__":
    app.run(debug=True)