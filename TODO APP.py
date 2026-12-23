import json
from pathlib import Path

from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)
FILE = Path(__file__).with_name("tasks.json")


def load():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return []


def save(tasks):
    FILE.write_text(json.dumps(tasks), encoding="utf-8")


PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My To-Do List</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; min-height: 100vh; background: #0f766e; padding: 24px 16px;
         font-family: "Trebuchet MS", sans-serif; }
  main { max-width: 520px; margin: auto; background: #fff; padding: 24px;
         border-radius: 12px; }
  h1 { margin-top: 0; color: #134e4a; }
  form { display: flex; gap: 8px; }
  input { flex: 1; min-width: 0; padding: 12px; font-size: 1rem;
          border: 2px solid #99f6e4; border-radius: 8px; }
  button { padding: 10px 14px; border: 0; border-radius: 8px; cursor: pointer;
           background: #0f766e; color: #fff; }
  ul { list-style: none; padding: 0; }
  li { display: flex; gap: 8px; align-items: center; padding: 10px 0;
       border-bottom: 1px solid #ccfbf1; }
  li span { flex: 1; overflow-wrap: anywhere; }
  li.done span { text-decoration: line-through; color: #6b7280; }
  .delete { background: #b91c1c; }
  footer { text-align: center; color: #ccfbf1; margin-top: 16px; }
</style>
</head>
<body>
<main>
  <h1>My To-Do List</h1>
  <form method="post" action="/add">
    <input name="task" placeholder="Write a task" required>
    <button>Add task</button>
  </form>
  <ul>
    {% for t in tasks %}
    <li class="{{ 'done' if t.done else '' }}">
      <span>{{ t.text }}</span>
      <form method="post" action="/done/{{ loop.index0 }}">
        <button>{{ 'Undo' if t.done else 'Done' }}</button>
      </form>
      <form method="post" action="/delete/{{ loop.index0 }}">
        <button class="delete">Delete</button>
      </form>
    </li>
    {% else %}
    <li>No tasks yet. Add your first one.</li>
    {% endfor %}
  </ul>
</main>
<footer>Made by M.Shaheryar</footer>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(PAGE, tasks=load())


@app.route("/add", methods=["POST"])
def add():
    text = request.form["task"].strip()
    if text:
        tasks = load()
        tasks.append({"text": text, "done": False})
        save(tasks)
    return redirect("/")


@app.route("/done/<int:number>", methods=["POST"])
def done(number):
    tasks = load()
    if number < len(tasks):
        tasks[number]["done"] = not tasks[number]["done"]
        save(tasks)
    return redirect("/")


@app.route("/delete/<int:number>", methods=["POST"])
def delete(number):
    tasks = load()
    if number < len(tasks):
        tasks.pop(number)
        save(tasks)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)