from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# -----------------------------
# Database Connection
# -----------------------------
def get_conn():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="college_website"
    )


# -----------------------------
# Home Route
# -----------------------------
@app.route("/")
def home():
    return "Faculty Server Running"


# -----------------------------
# Faculty Login
# -----------------------------
@app.route('/faculty/login', methods=['POST'])
def faculty_login():

    data = request.get_json()

    name = data.get("name")
    password = data.get("password")
    branch = data.get("branch")

    con = get_conn()
    cursor = con.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM faculty WHERE name=%s AND password=%s AND department=%s",
        (name, password, branch)
    )

    faculty = cursor.fetchone()
    con.close()

    if faculty:
        return jsonify({
            "success": True,
            "facultyName": faculty["name"],
            "branch": faculty["department"]
        })
    else:
        return jsonify({"success": False})


# -----------------------------
# Get Students by Branch
# -----------------------------
@app.route('/students', methods=['GET'])
def get_students():

    branch = request.args.get('branch')

    con = get_conn()
    cursor = con.cursor(dictionary=True)

    query = "SELECT pin, name FROM students WHERE branch=%s"
    cursor.execute(query, (branch,))

    students = cursor.fetchall()

    con.close()

    return jsonify(students)


# -----------------------------
# Attendance Page
# -----------------------------
@app.route('/attendance_page/<branch>')
def attendance_page(branch):

    con = get_conn()
    cursor = con.cursor(dictionary=True)

    cursor.execute(
        "SELECT pin, name FROM students WHERE branch=%s",
        (branch,)
    )

    students = cursor.fetchall()

    con.close()

    return render_template(
        "attendance.html",
        students=students,
        branch=branch
    )


# -----------------------------
# Save Attendance
# -----------------------------
@app.route('/save_attendance', methods=['POST'])
def save_attendance():

    date = request.form['date']
    time = request.form['time']
    branch = request.form['branch']

    con = get_conn()
    cursor = con.cursor()

    for key in request.form:

        if key.startswith("status_"):

            pin = key.split("_")[1]
            status = request.form[key]

            cursor.execute("""
                INSERT INTO attendance(pin,date,time,branch,status)
                VALUES(%s,%s,%s,%s,%s)
            """, (pin, date, time, branch, status))

    con.commit()
    con.close()

    return "Attendance Saved Successfully"


# -----------------------------
# Save Logbook
# -----------------------------
@app.route('/logbook', methods=['POST'])
def save_logbook():

    data = request.get_json()

    con = get_conn()
    cursor = con.cursor()

    cursor.execute("""
        INSERT INTO logbook (faculty_name, branch, date, time, topic)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data['faculty_name'],
        data['branch'],
        data['date'],
        data['time'],
        data['topic']
    ))

    con.commit()
    con.close()

    return jsonify({
        "message": "Logbook saved successfully"
    })


# -----------------------------
# Send Suggestion
# -----------------------------
@app.route('/suggestion', methods=['POST'])
def send_suggestion():

    data = request.get_json()

    con = get_conn()
    cursor = con.cursor()

    cursor.execute("""
        INSERT INTO suggestions (student_name, branch, message)
        VALUES (%s, %s, %s)
    """, (
        data['student_name'],
        data['branch'],
        data['message']
    ))

    con.commit()
    con.close()

    return jsonify({
        "message": "Suggestion sent to admin"
    })


# -----------------------------
# View Feedback
# -----------------------------
@app.route('/feedback', methods=['GET'])
def get_feedback():

    con = get_conn()
    cursor = con.cursor(dictionary=True)

    cursor.execute("SELECT student_name, message FROM feedback")

    feedback = cursor.fetchall()

    con.close()

    return jsonify(feedback)


# -----------------------------
# Run Server
# -----------------------------
if __name__ == '__main__':
    app.run(port=5000, debug=True)