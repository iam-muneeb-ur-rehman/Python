"""To-do list that is saved as JSON."""

import json
import tempfile
from pathlib import Path


class TodoList:
    def __init__(self, path):
        self.path = path
        self.tasks = json.loads(path.read_text()) if path.exists() else []

    def save(self):
        self.path.write_text(json.dumps(self.tasks, indent=2))

    def add(self, title):
        self.tasks.append({"title": title, "done": False})
        self.save()

    def finish(self, number):
        self.tasks[number - 1]["done"] = True
        self.save()

    def show(self):
        for number, task in enumerate(self.tasks, start=1):
            mark = "x" if task["done"] else " "
            print(f"{number}. [{mark}] {task['title']}")


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "todo.json"
    todo = TodoList(path)
    todo.add("learn decorators")
    todo.add("push code to GitHub")
    todo.finish(2)
    TodoList(path).show()  # read again from the file
