from flask import Flask, render_template, request, redirect
from models import init_db, add_schedule, get_all_schedules, delete_schedule

app = Flask(__name__)
init_db()  # Create tables if not exist

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        course = request.form["course"]
        section = request.form["section"]
        instructor = request.form["instructor"]
        timeslot = request.form["timeslot"]
        room = request.form["room"]
        course_type = request.form["course_type"]
        room_type = request.form["room_type"]

        message = add_schedule(course, section, instructor, timeslot, room, course_type, room_type)
        return render_template("message.html", message=message)

    return render_template("add_schedule.html")

@app.route("/view")
def view():
    schedules = get_all_schedules()
    return render_template("view_schedule.html", schedules=schedules)

@app.route("/delete/<int:schedule_id>", methods=["POST"])
def delete(schedule_id):
    delete_schedule(schedule_id)
    return redirect("/view")

if __name__ == "__main__":
    app.run(debug=True)
