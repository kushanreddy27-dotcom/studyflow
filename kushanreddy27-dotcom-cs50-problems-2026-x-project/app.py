from cs50 import SQL
from flask import Flask, render_template, redirect, session,request
from flask_session import Session
from helpers import login_required
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///studyflow.db")

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

completed_count = 0

@app.route("/login", methods=["GET","POST"])
def login():

    session.clear()
    if request.method == "GET":
        return render_template("login.html")
    else:
        if not request.form.get("username"):
            return render_template("error.html", message="no username")

        if not request.form.get("password"):
            return render_template("error.html",message="no password")

        rows = db.execute(
                    "SELECT * FROM users WHERE username = ?", request.form.get("username")
                )

                # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
                    rows[0]["hash"], request.form.get("password")
                ):
                return render_template("error.html", message="Username or Password you entered is wrong")

                # Remember which user has logged in
        session["user_id"] = rows[0]["id"]


        return redirect("/dashboard")


@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")
    else:
        username = request.form.get("username")
        if not username:
            return render_template("error.html",message="no username")

        password = request.form.get("password")
        if not password:
            return render_template("error.html",message="no password")

        passwordagain = request.form.get("passwordagain")
        if not passwordagain:
            return render_template("error.html",message="enter pawword again")

        if password != passwordagain:
            return render_template("error.html",message="password do not match")

        finalpassword = generate_password_hash(password)
        rows = db.execute("SELECT * FROM users WHERE username = ?",username)
        if len(rows) != 0:
            return render_template("error.html",message="Username already exist, Please choose diffrent one")

        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)",username, finalpassword)

        return redirect("/login")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dashboard")
@login_required
def dashboard():
    task = db.execute("SELECT COUNT(*) FROM task WHERE user_id = ?",session["user_id"])
    if task:
        task = task[0]["COUNT(*)"]
    else:
        task = 0

    assign = db.execute("SELECT COUNT(*) FROM assign WHERE user_id = ?",session["user_id"])
    if assign:
        assign = assign[0]["COUNT(*)"]
    else:
        assign = 0

    name = db.execute("SELECT username FROM users WHERE id = ?",session["user_id"])[0]["username"]

    total_task = assign + task

    return render_template("dashboard.html",total_task=total_task, name=name,completed_count=completed_count)


@app.route("/assignment", methods=["GET","POST"])
@login_required
def assignment():
    if request.method == "GET":
        assignments = db.execute("SELECT * FROM assign")
        return render_template("assign.html",assignments=assignments)
    else:
         task = request.form.get("task")
         if not task:
            return render_template("error1.html",message="no task given")

         subject = request.form.get("subject")
         if not subject:
            return render_template("error1.html",message="no subject given")

         deadline = request.form.get("deadline")
         if not deadline:
            return render_template("error1.html",message="no dead line given")

         db.execute("INSERT INTO assign (user_id, task, subject, deadline) VALUES (?, ?, ?, ?)"
                    ,session["user_id"], task, subject, deadline)


         return redirect("/assignment")


@app.route("/newtask",methods=["GET","POST"])
@login_required
def newtask():
    if request.method == "GET":
        return render_template("newtask.html")
    else:
        task = request.form.get("task")
        if not task:
            return render_template("error1.html",message="no task given")

        subject = request.form.get("subject")
        if not subject:
            return render_template("error1.html",message="no subject given")

        deadline = request.form.get("deadline")
        if not deadline:
            return render_template("error1.html",message="no dead line given")

        db.execute("INSERT INTO task (user_id, task, subject, deadline) VALUES (?, ?, ?, ?)"
                   ,session["user_id"], task, subject, deadline)

        return redirect("/tasks")

@app.route("/tasks")
@login_required
def tasks():
    if request.method == "GET":
        tasks = db.execute("SELECT * FROM task")
        return render_template("task.html",tasks=tasks)


@app.route("/completed", methods=["GET"])
@login_required
def completed():
    global completed_count
    if request.method == "GET":
       assignid = request.args.get("assignid")
       id = request.args.get("id")
       if id:
           db.execute("DELETE FROM task WHERE id = ?",id)
           completed_count += 1
           return redirect("/tasks")

       else:
           db.execute("DELETE FROM assign WHERE id = ?",assignid)
           completed_count += 1
           return redirect("/assignment")
