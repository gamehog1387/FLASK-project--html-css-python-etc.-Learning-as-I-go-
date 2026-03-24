from flask import Flask
from flask import url_for
from flask import render_template, request, redirect
import sqlite3
conn = sqlite3.connect("workouts.db")
c = conn.cursor()
c.execute(''' CREATE TABLE IF NOT EXISTS workouts (id INTEGER PRIMARY KEY, name Text, weight integer, reps Integer, date Integer Text)''')
conn.commit()
conn.close()
app = Flask(__name__)

@app.route('/')
def Index():
    return render_template('index.html', title='Home Page')
workouts = []
@app.route('/project')
def project():
    user = {'username': 'recruiter'}
    return render_template('project.html', title='project_1', username = user['username'], workouts=workouts)
@app.route("/add", methods=["POST"])
def add_workout():
    name = request.form["name"]
    reps = request.form["reps"]
    date = request.form["date"]
    weight = request.form["weight"]
    workouts.append({"name": name, "weight": weight, "reps": reps, "date": date})
    return redirect("/project")

@app.route("/delete", methods=["POST"])
def delete_workout():
    index = int(request.form["index"])
    if 0 <= index < len(workouts):
        workouts.pop(index)
    return redirect("project")


if __name__ == "__main__":
    app.run(debug=True)
