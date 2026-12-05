# 📝 Todo List

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat&logo=python&logoColor=white)
![colorama](https://img.shields.io/badge/colorama-terminal%20colors-brightgreen?style=flat)

A command-line to-do list app written in Python. Add tasks with a priority from 1 to 10, edit or remove them, sort them by priority, mark them as completed, and save everything to a CSV file so your list is still there the next time you run it — all from a simple numbered menu, with color-coded output in the terminal.

---

## ✨ Features

- **Add tasks** — name, description, and a priority from **1 to 10** (validated, so out-of-range values are rejected)
- **Show tasks** — the list is split into *incompleted* and *completed* sections, color-coded:
  - 🔴 **Red** — high-priority tasks (priority 1–3)
  - 🔵 **Light blue** — other incompleted tasks
  - 🟢 **Green** — completed tasks
- **Edit tasks** — change a task's name, description, or priority by its number
- **Remove tasks** — delete a task by its number
- **Sort by priority** — order the whole list from highest to lowest priority
- **Toggle status** — mark a task completed / incompleted
- **CSV persistence** — save tasks to `tasks.csv` and load them back; the file is loaded automatically every time the program starts
- **Automatic timestamps** — every task records the date and time it was created

---

## 🛠 Tech Stack

| Part | Technology |
|---|---|
| Language | Python 3 |
| Terminal colors | [colorama](https://pypi.org/project/colorama/) |
| Storage | CSV file (`tasks.csv`), via Python's built-in `csv` module |
| Standard library | `pathlib`, `datetime` |

The code is object-oriented: a `Task` class for a single task and a `To_Do_List` class that manages the collection.

---

## 📁 Project Structure

```
Todo-list/
├── Main.py            # The whole app: Task & To_Do_List classes and the menu loop
├── requirements.txt   # The only dependency: colorama
└── tasks.csv          # Created by the app — your saved tasks (not in this repo)
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3

### Installation

```bash
git clone https://github.com/negin-srv/Todo-list.git
cd Todo-list
pip install -r requirements.txt
```

### Run

```bash
python Main.py
```

On startup the program automatically loads any tasks previously saved in `tasks.csv` (in the same folder as `Main.py`). If the file doesn't exist yet, it simply starts with an empty list.

---

## 💻 Usage

When the program runs, you get this menu:

| Option | Action |
|---|---|
| 1 | Show tasks |
| 2 | Add tasks |
| 3 | Edit tasks |
| 4 | Remove tasks |
| 5 | Sort tasks (by priority) |
| 6 | Save tasks (to `tasks.csv`) |
| 7 | Load tasks (from `tasks.csv`) |
| 8 | Status of tasks (mark completed / incompleted) |
| 9 | Exit |

### Priorities

Each task gets a priority from **1 to 10**. The first three have names:

| Priority | Label |
|---|---|
| 1 | high |
| 2 | medium |
| 3 | low |
| 4–10 | shown as the number itself |

### Example session

```
**************<TO DO LIST>**************
Menu:
1. Show tasks
2. Add tasks
...
Enter your choice (1-9): 2
enter task name :Buy groceries
enter task description :Milk, eggs and bread
Enter task priority (1 to 10): 1
task added successfully.
```

> ⚠️ **Remember to save:** changes are kept in memory while the program runs. Choose **6 (Save tasks)** before exiting, otherwise unsaved changes are lost — loading on startup only reads what was last saved to `tasks.csv`.

---

## 💾 Data Storage

Tasks are stored in `tasks.csv` next to `Main.py`, with these columns:

```csv
name,description,priority,date,completed
Buy groceries,Milk eggs and bread,1,2026-12-05 10:30:00,False
```

---

## 📌 Notes

- Single-file program — everything lives in `Main.py`
- Tasks are stored locally in a plain CSV file; there is no database or account system
- No tests included

## 🗺 Roadmap

- [ ] Save automatically when exiting
- [ ] Add due dates for tasks
- [ ] Search tasks by name
- [ ] Add categories or tags
