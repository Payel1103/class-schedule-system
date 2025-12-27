import sqlite3

def connect():
    return sqlite3.connect("database.db")

def init_db():
    conn = connect()
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS schedule(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course TEXT,
        section TEXT,
        instructor TEXT,
        timeslot TEXT,
        room TEXT,
        course_type TEXT,
        room_type TEXT
    )''')

    conn.commit()
    conn.close()

def check_conflicts(instructor, room, timeslot):
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT * FROM schedule WHERE (instructor=? OR room=?) AND timeslot=?", (instructor, room, timeslot))
    conflict = c.fetchone()
    conn.close()
    return conflict

def add_schedule(course, section, instructor, timeslot, room, course_type, room_type):
    # Normalize inputs to avoid casing/whitespace bypassing validation
    course_type_norm = course_type.strip().upper()
    room_type_norm = room_type.strip().upper()
    instructor_norm = instructor.strip()
    room_norm = room.strip()
    timeslot_norm = timeslot.strip().upper()

    # Enforce course-room type match (covers LAB in LAB and THEORY in THEORY)
    if course_type_norm != room_type_norm:
        return "❌ Course type and room type must match (LAB in LAB room, THEORY in THEORY room)."

    # Conflict check: same instructor or same room in the same slot
    if check_conflicts(instructor_norm, room_norm, timeslot_norm):
        return "❌ Conflict! Instructor or Room already booked at this timeslot."

    conn = connect()
    c = conn.cursor()
    c.execute("INSERT INTO schedule(course, section, instructor, timeslot, room, course_type, room_type) VALUES (?,?,?,?,?,?,?)",
              (course.strip(), section.strip(), instructor_norm, timeslot_norm, room_norm, course_type_norm, room_type_norm))
    conn.commit()
    conn.close()

    return "✔ Schedule Added Successfully!"
    

def get_all_schedules():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT * FROM schedule")
    rows = c.fetchall()
    conn.close()
    return rows

def delete_schedule(schedule_id):
    conn = connect()
    c = conn.cursor()
    c.execute("DELETE FROM schedule WHERE id=?", (schedule_id,))
    conn.commit()
    conn.close()
