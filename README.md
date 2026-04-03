# Student Task Manager

## 📌 Project Overview

The Student Task Manager is a web-based application that helps students manage their daily tasks efficiently. It allows users to create, update, delete, and track tasks with a secure login system.

The application is built using Flask for backend development, MongoDB for database storage, and HTML/CSS for the frontend interface.

---

## 🎯 Features

* User Signup and Login (Authentication System)
* Add Tasks with Due Dates
* Edit Existing Tasks
* Delete Tasks
* Mark Tasks as Completed
* Filter Tasks (All / Pending / Completed)
* Separate Task Management for Each User

---

## 🛠️ Technologies Used

* Backend: Python (Flask)
* Database: MongoDB
* Frontend: HTML, CSS
* Authentication: Flask Sessions and Password Hashing (Werkzeug)

---

## 🗂️ Project Structure

```
task manager/
│── app.py
│── templates/
│   ├── index.html
│   ├── login.html
│   └── signup.html
│── .gitignore
│── README.md
```

---

## ⚙️ How to Run the Project

### 1. Install Required Libraries

```
pip install flask pymongo werkzeug
```

### 2. Start MongoDB Server

Make sure MongoDB is running on:

```
mongodb://localhost:27017/
```

### 3. Run the Application

```
python app.py
```

### 4. Open in Browser

```
http://127.0.0.1:5000
```

---

## 🔐 How It Works

* Users must sign up and log in to access the application
* Each task is stored in MongoDB with a reference to the logged-in user
* Tasks can be added, updated, marked as completed, or deleted
* Flask sessions are used to maintain user login state

---

## 🧪 Example Use Cases

### Example 1

A student logs in and adds tasks such as:

* Study Computer Networks
* Complete DBMS Assignment

### Example 2

The user marks tasks as completed and filters completed tasks to track progress

---

## ⚠️ Limitations

* No password recovery feature
* Basic user interface (no advanced UI framework)
* Runs only on local server (not deployed)

---

## 🚀 Future Improvements

* Add task priority levels (High, Medium, Low)
* Add search functionality
* Improve UI with modern frameworks (Bootstrap/React)
* Deploy on cloud platforms

---

## 👨‍💻 Author

Sharan Pasunuti
GitHub: https://github.com/sharanpasunuti
