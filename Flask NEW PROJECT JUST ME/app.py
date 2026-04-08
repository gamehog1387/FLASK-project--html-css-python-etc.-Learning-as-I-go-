from flask import Flask, flash
from flask import url_for
from flask import render_template, request, redirect
import sqlite3
conn = sqlite3.connect("workouts.db")
c = conn.cursor()
c.execute(''' CREATE TABLE IF NOT EXISTS workouts (id INTEGER PRIMARY KEY, name TEXT, weight INTEGER, reps INTEGER, date TEXT)''')
c.execute(''' CREATE TABLE IF NOT EXISTS goals (id INTEGER PRIMARY KEY, name TEXT, weight INTEGER, reps INTEGER, date TEXT)''')
conn.commit()
conn.close()
app = Flask(__name__)
app.secret_key = "728292"


@app.route('/')
def Index():
    return render_template('index.html', title='Home Page')
workouts = []
goals = []
def load_workouts():
    global workouts
    conn = sqlite3.connect("workouts.db")
    c = conn.cursor()
    c.execute('SELECT name, weight, reps, date FROM workouts')
    workouts[:] = [{"name":row[0], "weight":row[1], "reps":row[2], "date":row[3]} for row in c.fetchall()]
    conn.commit()
    conn.close()

def save_workout(name, weight, reps, date):
    conn = sqlite3.connect("workouts.db")
    c = conn.cursor()
    c.execute('INSERT INTO workouts (name, weight, reps, date) VALUES (?, ?, ?, ?)', (name, weight, reps, date))
    conn.commit()
    conn.close()
    load_workouts()

def delete_workout_from_db(index):
    global workouts
    if 0 <= index < len(workouts):
        conn = sqlite3.connect("workouts.db")
        c = conn.cursor()
        workout = workouts[index]
        c.execute('DELETE FROM workouts WHERE name = ? AND weight = ? AND reps = ? AND date = ?', (workout['name'], workout['weight'], workout['reps'], workout['date']))
        conn.commit()
        conn.close()
        load_workouts()

def load_goals():
    global goals
    conn = sqlite3.connect("workouts.db")
    c = conn.cursor()
    c.execute('SELECT name, weight, reps, date FROM goals')
    goals[:] = [{"name":row[0], "weight":row[1], "reps":row[2], "date":row[3]} for row in c.fetchall()]
    conn.commit()
    conn.close()

def save_goal(name, weight, reps, date):
    conn = sqlite3.connect("workouts.db")
    c = conn.cursor()
    c.execute('INSERT INTO goals (name, weight, reps, date) VALUES (?, ?, ?, ?)', (name, int(weight), int(reps), date))
    conn.commit()
    conn.close()
    load_goals()

def delete_goal(index):
    global goals
    if 0 <= index < len(goals):
        conn = sqlite3.connect("workouts.db")
        c = conn.cursor()
        c.execute('DELETE FROM goals WHERE id = ?', (index +1,))
        conn.commit()
        conn.close()
        load_goals()

load_workouts()
load_goals()

@app.route('/project')
def project():
    user = {'username': 'recruiter'}
    return render_template('project.html', title='project_1', username = user['username'], workouts=workouts, goals=goals)
@app.route("/add", methods=["POST"])
def add_workout():
    name = request.form["name"]
    reps = request.form["reps"]
    date = request.form["date"]
    weight = request.form["weight"]
    save_workout(name, weight, reps, date)
    flash("Workout added successfully!")
    return redirect("/project")


@app.route("/delete", methods=["POST"])
def delete_workout():
    index = int(request.form["index"])
    table = request.form.get("table", "workouts")
    index = int(request.form["index"])
    if table == "workouts":
        delete_workout_from_db(index)
    else:
        delete_goal(index)
    return redirect("/project")

@app.route("/add2", methods=["POST"])
def add_goal():
    name = request.form["name"]
    weight = request.form["weight"]
    reps = request.form["reps"]
    date = request.form["date"]
    save_goal(name, weight, reps, date)
    return redirect("/project")

@app.route("/aboutme")
def aboutme():
    return render_template('aboutme.html', title='About Me')



if __name__ == "__main__":
    app.run(debug=True)
