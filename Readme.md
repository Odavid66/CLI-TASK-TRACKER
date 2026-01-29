A simple command-line task manager written in Python that lets you create, update, delete, and track tasks using a local JSON file for storage.

This project is intended as a lightweight introduction to file handling, command-line arguments, and basic CRUD operations in Python.

Features:
1.Add new tasks
2.Update existing task descriptions
3.Delete tasks
4.Mark tasks as todo, in-progress, or done
5.List all tasks
6.Filter tasks by status
7.Persistent storage using a JSON file (tasks.json)

Requirements:
-Python 3.x
-No external libraries required (uses only the Python standard library)

Usage:
All commands are run from the terminal.
--python task_manager.py <command> [arguments]
The program stores tasks in a file named tasks.json in the same directory.

Commands
    Add a Task:
    --python task_manager.py add "Task description"
    Creates a new task with status todo.
    Update a Task:
    --python task_manager.py update <id> "New description"
    Updates the description of the specified task.
    Delete a Task:
    --python task_manager.py delete <id>
    Removes a task permanently.
    Mark Task as In Progress:
    --python task_manager.py mark-in-progress <id>
    Changes the task status to in-progress.
    Mark Task as Done:
    --python task_manager.py mark-done <id>
    Changes the task status to done.
    List All Tasks;
    --python task_manager.py list-all
    Displays every task regardless of status.
    List Tasks by Status:
    --python task_manager.py list <status>
    Valid statuses:
    todo
    in-progress
    done

Data Storage:
Tasks are stored in tasks.json using the following structure:

{
  "1": {
    "ID": 1,
    "Description": "Example task",
    "Status": "todo"
  }
}

Task IDs are automatically generated and incremented.

Notes:
this project is designed for learning and experimentation.
It is not intended for concurrent or multi-user usage.
Deleting a task permanently removes it from storage.

Future Improvements:
--Better error messages
--Prevent duplicate task descriptions
--Improved status filtering output
--Refactor logic into classes/modules
--Unit testing

License--> This project is free to use for learning and personal projects.