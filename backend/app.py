from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# ---------------------------------------
# HOME
# ---------------------------------------
@app.route("/")
def home():
    return "College Website Server Running"


# ---------------------------------------
# DATABASE CONNECTION
# ---------------------------------------
def get_conn():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="college_website"
    )


# =========================================================
# ADMIN LOGIN
# =========================================================
@app.route("/admin-login", methods=["POST"])
def admin_login():

    data = request.json
    username = data.get("username")
    password = data.get("password")

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    cur.execute(
        "SELECT * FROM admin WHERE username=%s AND password=%s",
        (username, password)
    )

    admin = cur.fetchone()
    conn.close()

    if admin:
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "fail"})


# =========================================================
# FACULTY LOGIN
# =========================================================
@app.route("/faculty-login", methods=["POST"])
def faculty_login():

    data = request.json
    name = data.get("name")
    password = data.get("password")
    department = data.get("department")

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    cur.execute(
        "SELECT * FROM faculty WHERE name=%s AND password=%s AND department=%s",
        (name, password, department)
    )

    faculty = cur.fetchone()
    conn.close()

    if faculty:
        return jsonify({
            "status": "success",
            "faculty": faculty["name"],
            "department": faculty["department"]
        })
    else:
        return jsonify({"status": "fail"})


# =========================================================
# HOD LOGIN
# =========================================================
@app.route("/hod-login", methods=["POST"])
def hod_login():

    data = request.json
    name = data.get("name")
    password = data.get("password")
    department = data.get("department")

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    cur.execute(
        "SELECT * FROM hod WHERE name=%s AND password=%s AND department=%s",
        (name, password, department)
    )

    hod = cur.fetchone()
    conn.close()

    if hod:
        return jsonify({
            "status": "success",
            "hod": hod["name"],
            "department": hod["department"]
        })
    else:
        return jsonify({"status": "fail"})


# =========================================================
# FACULTY CRUD (ADMIN)
# =========================================================
@app.route("/faculty", methods=["GET", "POST", "DELETE"])
def faculty():

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    if request.method == "GET":
        cur.execute("SELECT * FROM faculty")
        data = cur.fetchall()
        conn.close()
        return jsonify(data)

    if request.method == "POST":
        d = request.json
        cur.execute(
            "INSERT INTO faculty (name,department) VALUES (%s,%s)",
            (d["name"], d["department"])
        )
        conn.commit()
        conn.close()
        return jsonify({"status": "faculty added"})

    if request.method == "DELETE":
        cur.execute("DELETE FROM faculty")
        conn.commit()
        conn.close()
        return jsonify({"status": "all faculty deleted"})


@app.route("/faculty/<int:id>", methods=["PUT", "DELETE"])
def faculty_id(id):

    conn = get_conn()
    cur = conn.cursor()

    if request.method == "PUT":

        d = request.json

        cur.execute(
            "UPDATE faculty SET name=%s,password=%s,department=%s WHERE id=%s",
            (d["name"], d["password"], d["department"], id)
        )

        conn.commit()
        conn.close()
        return jsonify({"status": "faculty updated"})

    if request.method == "DELETE":

        cur.execute("DELETE FROM faculty WHERE id=%s", (id,))
        conn.commit()
        conn.close()
        return jsonify({"status": "faculty deleted"})


# =========================================================
# HOD CRUD
# =========================================================
@app.route("/hod", methods=["GET", "POST", "DELETE"])
def hod():

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    if request.method == "GET":
        cur.execute("SELECT * FROM hod")
        data = cur.fetchall()
        conn.close()
        return jsonify(data)

    if request.method == "POST":

        d = request.json

        cur.execute(
            "INSERT INTO hod (name,department) VALUES (%s,%s)",
            (d["name"], d["department"])
        )

        conn.commit()
        conn.close()
        return jsonify({"status": "hod added"})

    if request.method == "DELETE":

        cur.execute("DELETE FROM hod")
        conn.commit()
        conn.close()
        return jsonify({"status": "all hod deleted"})


@app.route("/hod/<int:id>", methods=["PUT", "DELETE"])
def hod_id(id):

    conn = get_conn()
    cur = conn.cursor()

    if request.method == "PUT":

        d = request.json

        cur.execute(
            "UPDATE hod SET name=%s,password=%s,department=%s WHERE id=%s",
            (d["name"], d["password"], d["department"], id)
        )

        conn.commit()
        conn.close()
        return jsonify({"status": "hod updated"})

    if request.method == "DELETE":

        cur.execute("DELETE FROM hod WHERE id=%s", (id,))
        conn.commit()
        conn.close()
        return jsonify({"status": "hod deleted"})


# =========================================================
# STUDENTS CRUD
# =========================================================
@app.route("/students", methods=["GET", "POST", "DELETE"])
def students():

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    if request.method == "GET":
        cur.execute("SELECT * FROM students")
        data = cur.fetchall()
        conn.close()
        return jsonify(data)

    if request.method == "POST":

        d = request.json

        cur.execute("""
        INSERT INTO students (name,pin,branch,year)
        VALUES (%s,%s,%s,%s)
        """, (d["name"], d["pin"], d["branch"], d["year"]))

        conn.commit()
        conn.close()
        return jsonify({"status": "student added"})

    if request.method == "DELETE":

        cur.execute("DELETE FROM students")
        conn.commit()
        conn.close()
        return jsonify({"status": "all students deleted"})


@app.route("/students/<int:id>", methods=["PUT", "DELETE"])
def students_id(id):

    conn = get_conn()
    cur = conn.cursor()

    if request.method == "PUT":

        d = request.json

        cur.execute("""
        UPDATE students
        SET name=%s,pin=%s,branch=%s,year=%s
        WHERE id=%s
        """, (d["name"], d["pin"], d["branch"], d["year"], id))

        conn.commit()
        conn.close()
        return jsonify({"status": "student updated"})

    if request.method == "DELETE":

        cur.execute("DELETE FROM students WHERE id=%s", (id,))
        conn.commit()
        conn.close()
        return jsonify({"status": "student deleted"})
    
    


#--view suggestions-------
@app.route('/viewsuggestions', methods=['GET'])
def view_suggestions():

    con = get_conn()
    cursor = con.cursor(dictionary=True)

    cursor.execute("SELECT * FROM suggestions")
    suggestions = cursor.fetchall()

    con.close()

    return jsonify(suggestions)


# =========================================================
# GET STUDENTS FOR ATTENDANCE
# =========================================================
@app.route("/attendance/students/<branch>", methods=["GET"])
def get_students(branch):

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    cur.execute(
        "SELECT name,pin FROM students WHERE branch=%s",
        (branch,)
    )

    students = cur.fetchall()
    conn.close()

    return jsonify(students)


# =========================================================
# SAVE ATTENDANCE
# =========================================================
@app.route("/attendance/save", methods=["POST"])
def save_attendance():

    data = request.json

    date = data["date"]
    branch = data["branch"]
    attendance = data["attendance"]

    conn = get_conn()
    cur = conn.cursor()

    for student in attendance:

        pin = student["pin"]
        status = student["status"]

        cur.execute("""
        INSERT INTO attendance(pin,date,branch,status)
        VALUES(%s,%s,%s,%s)
        """, (pin, date, branch, status))

    conn.commit()
    conn.close()

    return jsonify({"status": "attendance saved"})


# =========================================================
# FEEDBACK MODULE
# =========================================================
@app.route("/feedback", methods=["POST", "GET"])
def feedback():

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":

        data = request.json

        cur.execute("""
        INSERT INTO feedback(student_name,message)
        VALUES(%s,%s)
        """, (data["student_name"], data["message"]))

        conn.commit()
        conn.close()
        return jsonify({"status": "feedback sent"})

    if request.method == "GET":

        cur.execute("SELECT * FROM feedback")
        data = cur.fetchall()
        conn.close()
        return jsonify(data)


# =========================================================
# MATERIALS MODULE
# =========================================================
@app.route("/materials", methods=["POST", "GET"])
def materials():

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":

        data = request.json

        cur.execute("""
        INSERT INTO materials(title,link,department)
        VALUES(%s,%s,%s)
        """, (data["title"], data["link"], data["department"]))

        conn.commit()
        conn.close()
        return jsonify({"status": "material added"})

    if request.method == "GET":

        cur.execute("SELECT * FROM materials")
        data = cur.fetchall()
        conn.close()
        return jsonify(data)


# =========================================================
# SUGGESTIONS MODULE
# =========================================================
@app.route("/suggestions", methods=["POST", "GET"])
def suggestions():

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":

        data = request.json

        cur.execute("""
        INSERT INTO suggestions(student_name,branch,message)
        VALUES(%s,%s,%s)
        """, (data["student_name"], data["branch"], data["message"]))

        conn.commit()
        conn.close()
        return jsonify({"status": "suggestion sent"})

    if request.method == "GET":

        cur.execute("SELECT * FROM suggestions")
        data = cur.fetchall()
        conn.close()
        return jsonify(data)


# =========================================================
# HOD DASHBOARD
# =========================================================
@app.route("/hod-dashboard/<department>", methods=["GET"])
def hod_dashboard(department):

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    cur.execute(
        "SELECT id,name FROM faculty WHERE department=%s",
        (department,)
    )
    faculty = cur.fetchall()

    cur.execute(
        "SELECT id,name,pin FROM students WHERE branch=%s",
        (department,)
    )
    students = cur.fetchall()

    cur.execute(
        "SELECT COUNT(*) AS total_faculty FROM faculty WHERE department=%s",
        (department,)
    )
    faculty_count = cur.fetchone()

    cur.execute(
        "SELECT COUNT(*) AS total_students FROM students WHERE branch=%s",
        (department,)
    )
    student_count = cur.fetchone()

    conn.close()

    return jsonify({
        "total_faculty": faculty_count["total_faculty"],
        "total_students": student_count["total_students"],
        "faculty_details": faculty,
        "student_details": students
    })


# =========================================================
# TIMETABLE
# =========================================================
@app.route("/hod/timetable", methods=["POST"])
def hod_timetable():

    data = request.json
    branch = data["branch"]
    year = data["year"]
    sem = data["sem"]

    conn = get_conn()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
    SELECT subject,faculty,time,day
    FROM timetable
    WHERE branch=%s AND year=%s AND sem=%s
    """, (branch, year, sem))

    timetable = cur.fetchall()
    conn.close()

    return jsonify(timetable)


# =========================================================
# RUN SERVER
# =========================================================
if __name__ == "__main__":
    app.run(port=5000, debug=True)