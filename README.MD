# 🗓️ Task Scheduler (CLI-based)

A simple command-line task scheduler built in Python. This tool allows users to manage tasks with priorities, due dates, and completion status, all stored locally.

## 🎯 Features

- Add tasks with title, description, priority (1–5), and due date (YYYY-MM-DD)
- List all tasks with current status
- Sort tasks by:
  - 📅 Due date
  - ⬆️ Priority
- Mark tasks as complete ✅
- View summary:
  - Total tasks
  - Incomplete tasks
  - Deadlines within next 3 days
- Save/load tasks from `tasks.json`

---

## 📦 Requirements

- Python 3.6+

You do **not** need any external libraries. All functionality is built using standard libraries.

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/task-scheduler.git
   cd task-scheduler

2. Run the program:
   ```python task.py

##  🗃️ File Structure
    task_scheduler/
    ├── task.py               # Task class definition
    ├── task_manager.py       # TaskManager class for operations
    ├── task_scheduler.py     # CLI interface
    ├── tasks.json            # Local data store (auto-generated)
    └── README.md             # Instructions


## 💾 Data Format

Tasks are stored in a JSON file (tasks.json) in the following format:

    tasks.json
    [
     {
       "title": "Example Task",
       "description": "Description goes here",
       "priority": 2,
       "due_date": "2025-08-10",
       "is_complete": false
     }
    ] 

## ✅ Author
[G KARAN THEVAR]