import os
from flask import Flask, render_template_string, redirect, request, send_file
from planner import generate_schedule
from exports import export_pdf
from database import create_tables, insert_default_employees, connect

app = Flask(__name__)

create_tables()
insert_default_employees()

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Planning Cuisine - La Casa Leon</title>
    <style>
        body {
            font-family: Arial;
            background: #111820;
            color: white;
            padding: 30px;
        }
        h1 {
            color: #d4af37;
            text-align: center;
        }
        .card {
            background: #1e2a35;
            padding: 20px;
            border-radius: 12px;
            margin-bottom: 20px;
        }
        button {
            background: #d4af37;
            color: #111;
            border: none;
            padding: 12px 20px;
            border-radius: 8px;
            font-weight: bold;
            cursor: pointer;
        }
        textarea {
            width: 100%;
            height: 400px;
            margin-top: 20px;
            font-size: 14px;
            padding: 15px;
        }
        select {
            padding: 10px;
            margin: 5px;
        }
    </style>
</head>
<body>

<h1>LA CASA LEON - PLANNING CUISINE</h1>

<div class="card">
    <form action="/generate" method="post">
        <button type="submit">Générer le planning</button>
    </form>
</div>

<div class="card">
    <h3>Ajouter une contrainte semaine</h3>
    <form action="/add_request" method="post">
        <select name="employee">
            {% for e in employees %}
            <option>{{ e }}</option>
            {% endfor %}
        </select>

        <select name="day">
            {% for d in days %}
            <option>{{ d }}</option>
            {% endfor %}
        </select>

        <select name="shift">
            <option>Midi</option>
            <option>Soir</option>
        </select>

        <select name="request_type">
            <option>OFF</option>
            <option>ON</option>
        </select>

        <button type="submit">Ajouter</button>
    </form>

    <br>

    <form action="/clear_requests" method="post">
        <button type="submit">Vider contraintes semaine</button>
    </form>
</div>

<div class="card">
    <form action="/pdf" method="post">
        <button type="submit">Exporter PDF</button>
    </form>
</div>

<div class="card">
    <h3>Planning généré</h3>
    <textarea readonly>{{ planning }}</textarea>
</div>

</body>
</html>
"""

CURRENT_PLANNING = ""


def get_employees():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT name FROM employees WHERE active=1 ORDER BY name")
    data = [r[0] for r in cur.fetchall()]
    conn.close()
    return data


@app.route("/")
def home():
    return render_template_string(
        HTML,
        planning=CURRENT_PLANNING,
        employees=get_employees(),
        days=["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
    )


@app.route("/generate", methods=["POST"])
def generate():
    global CURRENT_PLANNING
    CURRENT_PLANNING = generate_schedule()
    return redirect("/")


@app.route("/add_request", methods=["POST"])
def add_request():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO requests (week, employee, day, shift, request_type)
        VALUES (1, ?, ?, ?, ?)
    """, (
        request.form["employee"],
        request.form["day"],
        request.form["shift"],
        request.form["request_type"]
    ))

    conn.commit()
    conn.close()

    return redirect("/")
@app.route("/clear_requests", methods=["POST"])
def clear_requests():
    global CURRENT_PLANNING

    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM requests WHERE week=1")
    conn.commit()
    conn.close()

    CURRENT_PLANNING = ""

    return redirect("/")

@app.route("/pdf", methods=["POST"])
def pdf():
    global CURRENT_PLANNING

    if not CURRENT_PLANNING:
        CURRENT_PLANNING = generate_schedule()

    os.makedirs("exports", exist_ok=True)

    file_path = os.path.join("exports", "planning_cuisine.pdf")

    export_pdf(CURRENT_PLANNING, file_path)

    return redirect("/download_pdf")


@app.route("/download_pdf")
def download_pdf():
    file_path = os.path.join("exports", "planning_cuisine.pdf")

    return send_file(
        file_path,
        as_attachment=True,
        download_name="Planning_Cuisine_La_Casa_Leon.pdf",
        mimetype="application/pdf"
    )


if __name__ == "__main__":
   app.run(host="0.0.0.0", port=5000, debug=True)