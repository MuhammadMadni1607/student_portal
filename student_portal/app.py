from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)
file_name = "students.json"

# Load students from JSON
def load_students():
    try:
        with open(file_name, "r") as f:
            return json.load(f)
    except:
        return []

# Save students to JSON
def save_students(data):
    with open(file_name, "w") as f:
        json.dump(data, f, indent=4)

# Home page
@app.route('/')
def home():
    return render_template("index.html")

# Add student page
@app.route('/add', methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        roll_no = request.form["roll_no"]
        department = request.form["department"]
        email = request.form["email"]

        students = load_students()

        # Check duplicate roll number
        for s in students:
            if s["roll_no"] == roll_no:
                return "❌ Student with this roll number already exists!"

        # Add new student
        students.append({"name": name, "roll_no": roll_no, "department": department, "email": email})
        save_students(students)
        return redirect("/students")

    return render_template("add.html")

# View all students page
@app.route('/students')
def students():
    all_students = load_students()
    return render_template("students.html", students=all_students)

if __name__ == "__main__":
    app.run(debug=True)
