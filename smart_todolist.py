import json
from datetime import datetime

class Task:
    def __init__(self, title, priority="Medium", due_date=None, completed=False):
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.completed = completed

    def to_dict(self):
        return {
            "title": self.title,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed,
        }


class SmartTodoList:
    FILE_NAME = "tasks.json"

    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def add_task(self, title, priority, due_date):
        task = Task(title, priority, due_date)
        self.tasks.append(task)
        self.save_tasks()
        print("✅ Task added successfully!")

    def show_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return

        print("\n=== TASK LIST ===")
        sorted_tasks = sorted(
            self.tasks,
            key=lambda x: (
                x.completed,
                {"High": 1, "Medium": 2, "Low": 3}.get(x.priority, 4),
            ),
        )

        for i, task in enumerate(sorted_tasks, start=1):
            status = "✅ Done" if task.completed else "⏳ Pending"
            print(
                f"{i}. {task.title}\n"
                f"   Priority: {task.priority}\n"
                f"   Due Date: {task.due_date}\n"
                f"   Status: {status}\n"
            )

    def complete_task(self, index):
        try:
            self.tasks[index - 1].completed = True
            self.save_tasks()
            print("🎉 Task marked as completed!")
        except IndexError:
            print("❌ Invalid task number")

    def delete_task(self, index):
        try:
            removed = self.tasks.pop(index - 1)
            self.save_tasks()
            print(f"🗑 Deleted: {removed.title}")
        except IndexError:
            print("❌ Invalid task number")

    def save_tasks(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump(
                [task.to_dict() for task in self.tasks],
                file,
                indent=4,
            )

    def load_tasks(self):
        try:
            with open(self.FILE_NAME, "r") as file:
                data = json.load(file)

                for item in data:
                    self.tasks.append(
                        Task(
                            item["title"],
                            item["priority"],
                            item["due_date"],
                            item["completed"],
                        )
                    )
        except FileNotFoundError:
            pass

    def smart_recommendation(self):
        pending = [t for t in self.tasks if not t.completed]

        if not pending:
            print("🎉 No pending tasks!")
            return

        high_priority = [
            t for t in pending if t.priority.lower() == "high"
        ]

        if high_priority:
            print("\n⭐ Recommended Task:")
            print(f"Focus on: {high_priority[0].title}")
            return

        pending.sort(
            key=lambda x: (
                datetime.strptime(
                    x.due_date,
                    "%Y-%m-%d"
                ) if x.due_date else datetime.max
            )
        )

        print("\n⭐ Recommended Task:")
        print(f"Focus on: {pending[0].title}")


def main():
    todo = SmartTodoList()

    while True:
        print("\n==== SMART TODO LIST ====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Smart Recommendation")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            title = input("Task Title: ")
            priority = input(
                "Priority (High/Medium/Low): "
            )
            due_date = input(
                "Due Date (YYYY-MM-DD): "
            )

            todo.add_task(title, priority, due_date)

        elif choice == "2":
            todo.show_tasks()

        elif choice == "3":
            todo.show_tasks()
            index = int(input("Task Number: "))
            todo.complete_task(index)

        elif choice == "4":
            todo.show_tasks()
            index = int(input("Task Number: "))
            todo.delete_task(index)

        elif choice == "5":
            todo.smart_recommendation()

        elif choice == "6":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()