from flask import Flask, render_template, request, redirect, session
from pymongo import MongoClient
from bson.objectid import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "secret123"  # session key

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["task_db"]
tasks = db["tasks"]
users = db["users"]

# ---------------- AUTH ----------------

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        existing = users.find_one({"username": username})

        if existing:
            return "User already exists"

        hashed_pw = generate_password_hash(password)

        users.insert_one({
            "username": username,
            "password": hashed_pw
        })

        return redirect('/login')

    return render_template('signup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = users.find_one({"username": username})

        if user and check_password_hash(user['password'], password):
            session['user'] = username
            return redirect('/')
        else:
            return "Invalid credentials"

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# ---------------- TASK ROUTES ----------------

@app.route('/')
def index():
    if 'user' not in session:
        return redirect('/login')

    user_tasks = list(tasks.find({"user": session['user']}))
    return render_template('index.html', tasks=user_tasks, filter="All")


@app.route('/add', methods=['POST'])
def add_task():
    if 'user' not in session:
        return redirect('/login')

    task = request.form['task']
    due = request.form['due']

    existing = tasks.find_one({
        "task": task,
        "user": session['user']
    })

    if task.strip() != "" and not existing:
        tasks.insert_one({
            "task": task,
            "status": "pending",
            "due": due,
            "user": session['user']
        })

    return redirect('/')


@app.route('/complete/<id>')
def complete_task(id):
    tasks.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"status": "completed"}}
    )
    return redirect('/')


@app.route('/delete/<id>')
def delete_task(id):
    tasks.delete_one({"_id": ObjectId(id)})
    return redirect('/')


@app.route('/edit/<id>', methods=['POST'])
def edit_task(id):
    new_task = request.form['updated_task']
    new_due = request.form['updated_due']

    if new_task.strip() != "":
        tasks.update_one(
            {"_id": ObjectId(id)},
            {"$set": {"task": new_task, "due": new_due}}
        )

    return redirect('/')


@app.route('/filter/<status>')
def filter_tasks(status):
    if 'user' not in session:
        return redirect('/login')

    if status == "all":
        filtered = list(tasks.find({"user": session['user']}))
    else:
        filtered = list(tasks.find({
            "status": status,
            "user": session['user']
        }))

    return render_template('index.html', tasks=filtered, filter=status.capitalize())


if __name__ == "__main__":
    app.run(debug=True)
