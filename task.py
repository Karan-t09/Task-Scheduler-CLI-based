import json
from datetime import datetime, timedelta
import os

class Task:
    def __init__(self, title, description, priority, due_date, is_complete=False):
        self.title = title
        self.description = description
        self.priority = priority  # 1 (highest) to 5 (lowest)
        self.due_date = due_date  # YYYY-MM-DD
        self.is_complete = is_complete

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date,
            "is_complete": self.is_complete
        }

    @staticmethod
    def from_dict(data):
        return Task(
            title=data["title"],
            description=data["description"],
            priority=data["priority"],
            due_date=data["due_date"],
            is_complete=data["is_complete"]
        )


class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    def add_task(self, task):
        self.tasks.append(task)
        print("Task added successfully.")

    def list_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return
        for idx, task in enumerate(self.tasks, start=1):
            status = "✅ Done" if task.is_complete else "❌ Incomplete"
            print(f"\n[{idx}] {task.title}\nDescription: {task.description}\nPriority: {task.priority}\nDue: {task.due_date}\nStatus: {status}")

    def sort_by_due_date(self):
        self.tasks.sort(key=lambda t: datetime.strptime(t.due_date, "%Y-%m-%d"))

    def sort_by_priority(self):
        self.tasks.sort(key=lambda t: t.priority)

    def mark_complete(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].is_complete = True
            print("Task marked as complete.")
        else:
            print("Invalid task number.")

    def view_summary(self):
        incomplete = [t for t in self.tasks if not t.is_complete]
        upcoming = [t for t in incomplete if datetime.strptime(t.due_date, "%Y-%m-%d") <= datetime.now() + timedelta(days=3)]
        print(f"\nTotal tasks: {len(self.tasks)}")
        print(f"Incomplete tasks: {len(incomplete)}")
        print(f"Upcoming deadlines (next 3 days): {len(upcoming)}")

    def save_tasks(self):
        with open(self.filename, "w") as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4)

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(t) for t in data]




def main():
    manager = TaskManager()

    while True:
        print("\n===== TASK SCHEDULER MENU =====")
        print("1. Add Task")
        print("2. List All Tasks")
        print("3. Sort Tasks by Due Date")
        print("4. Sort Tasks by Priority")
        print("5. Mark Task as Complete")
        print("6. View Summary")
        print("7. Save and Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            title = input("Enter title: ")
            description = input("Enter description: ")
            try:
                priority = int(input("Enter priority (1-5): "))
                due_date = input("Enter due date (YYYY-MM-DD): ")
                datetime.strptime(due_date, "%Y-%m-%d")  # Validate date
                task = Task(title, description, priority, due_date)
                manager.add_task(task)
            except ValueError:
                print("Invalid input. Please enter correct priority and date format.")

        elif choice == "2":
            manager.list_tasks()

        elif choice == "3":
            manager.sort_by_due_date()
            print("Tasks sorted by due date.")

        elif choice == "4":
            manager.sort_by_priority()
            print("Tasks sorted by priority.")

        elif choice == "5":
            manager.list_tasks()
            try:
                index = int(input("Enter task number to mark as complete: ")) - 1
                manager.mark_complete(index)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "6":
            manager.view_summary()

        elif choice == "7":
            manager.save_tasks()
            print("Tasks saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please select between 1-7.")


if __name__ == "__main__":
    main()
