import sqlite3

from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>college FAQ helper </h1> <p>it works</p>"

@app.route("/about")
def about():
    return "<h1>About</h1> <p>This is the about page and it works</p>"

@app.route("/about/<name>")
def about_name(name):
    return f"<h1>About {name}</h1> <p>about/{name} works</p>"

@app.route("/register")
def register():
    return """
    <h1>Register</h1>
    <form action="/result" method="POST">
        Name: <input type="text" name="name" required><br><br>
        Register Number: <input type="text" name="regno" required><br><br>
        <button type="submit">Submit</button>
    </form>
    """

@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    regno = request.form["regno"]
    return f"<h1>Details</h1> <p>Name: {name}</p> <p>Register Number: {regno}</p>"

def db():
    con = sqlite3.connect("students.db")
    con.execute("CREATE TABLE IF NOT EXISTS student (name TEXT PRIMARY KEY, branch TEXT)")
    return con

@app.route("/student")
def student():
    return """
    <h1>Student</h1>
    <form action="/student_result" method="POST">
        Name: <input type="text" name="name" required><br><br>
        Branch: <input type="text" name="branch" required><br><br>
        <button type="submit" name="action" value="insert">Insert</button>
        <button type="submit" name="action" value="update">Update</button>
    </form>
    """

@app.route("/student_result", methods=["POST"])
def student_result():
    name = request.form["name"]
    branch = request.form["branch"]
    action = request.form["action"]
    con = db()
    if action == "insert":
        try:
            con.execute("INSERT INTO student VALUES (?, ?)", (name, branch))
            msg = "Inserted"
        except sqlite3.IntegrityError:
            msg = "Name already exists, use Update"
    else:
        cur = con.execute("UPDATE student SET branch=? WHERE name=?", (branch, name))
        msg = "Updated" if cur.rowcount else "Name not found, use Insert"
    con.commit()
    con.close()
    return f"<h1>{msg}</h1> <p>Name: {name}</p> <p>Branch: {branch}</p> <p>Clicked: {action}</p>"


if __name__ == "__main__":
    app.run(debug=True)