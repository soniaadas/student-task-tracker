
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

tasks = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Task Tracker</title>
    <style>
        body {
            font-family: Arial;
            background: #f0f4f8;
            text-align: center;
            padding: 40px;
        }
        .container {
            background: white;
            max-width: 500px;
            margin: auto;
            padding: 25px;
            border-radius: 12px;
        }
        input {
            padding: 10px;
            width: 65%;
        }
        button {
            padding: 10px;
            cursor: pointer;
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 5px;
        }
        li {
            margin: 15px;
            text-align: left;
        }
        .done {
            text-decoration: line-through;
            color: gray;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Student Task Tracker</h1>
        <p>Manage your daily academic tasks!</p>

        <form action="/add" method="POST">
            <input name="task" placeholder="Enter a new task" required>
            <button type="submit">Add Task</button>
        </form>

        <h3>My Tasks</h3>
        <ul>
        {% for task in tasks %}
            <li>
                <span class="{{ 'done' if task.done else '' }}">
                    {{ task.name }}
                </span>
                <form action="/complete/{{ loop.index0 }}" method="POST"
                      style="display:inline">
                    <button type="submit">Done</button>
                </form>
                <form action="/delete/{{ loop.index0 }}" method="POST"
                      style="display:inline">
                    <button type="submit">Delete</button>
                </form>
            </li>
        {% endfor %}
        </ul>

        <p>Total Tasks: {{ tasks|length }}</p>
<p>Completed: {{ tasks|selectattr('done')|list|length }}</p>
<p>Pending: {{ tasks|rejectattr('done')|list|length }}</p>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    name = request.form.get("task")
    if name:
        tasks.append({"name": name, "done": False})
    return redirect("/")

@app.route("/complete/<int:index>", methods=["POST"])
def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
    return redirect("/")

@app.route("/delete/<int:index>", methods=["POST"])
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
