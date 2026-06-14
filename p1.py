from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

tasks = []

html = """
<!DOCTYPE html>
<html>
<head>
    <title>To-Do List</title>
    <style>
        body{
            font-family: Arial;
            text-align:center;
            background: linear-gradient(135deg, #ff6b6b, #feca57, #48dbfb, #5f27cd);
            color:white;
            padding:30px;
        }

        input{
            padding:10px;
            width:250px;
        }

        button{
            padding:10px;
            cursor:pointer;
        }

        li{
            margin:10px;
            font-size:20px;
        }
    </style>
</head>
<body>

    <h1>📝 My To-Do List</h1>

    <form action="/add" method="post">
        <input type="text" name="task" placeholder="Enter task" required>
        <button type="submit">Add Task</button>
    </form>

    <ul>
        {% for task in tasks %}
            <li>{{ task }}</li>
        {% endfor %}
    </ul>

    <form action="/clear" method="post">
        <button type="submit">Clear All</button>
    </form>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    tasks.append(request.form["task"])
    return redirect("/")

@app.route("/clear", methods=["POST"])
def clear():
    tasks.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)