
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []
next_id = 1

@app.route("/", methods=["GET", "POST"])
def home():
    global next_id

    if request.method == "POST":
        title = request.form.get("title", "").strip()

        if title:
            tasks.append({
                "id": next_id,
                "title": title,
                "done": False
            })
            next_id += 1

        return redirect(url_for("home"))

    completed = sum(1 for task in tasks if task["done"])
    remaining = len(tasks) - completed

    return render_template(
        "index.html",
        tasks=tasks,
        completed=completed,
        remaining=remaining,
        total=len(tasks)
    )


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break

    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
