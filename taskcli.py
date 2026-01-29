import json
import sys

filename = 'tasks.json'
tasks = {}



class task:
    
    def __init__(self,ID,Description,Status):
        self.ID = ID
        self.Description = Description
        self.Status = Status;

def load_json():
    try:
        with open (filename,'r',encoding='utf-8') as f:
            tasks = json.load(f)
            tasks = {int(k):v for k,v in tasks.items()}
            return tasks
    except FileNotFoundError:
        return {} 
    except json.JSONDecodeError as e:
        print(f"error loading json: {e}")
        return {}

def save_json(tasks:dict):
    try:
        with open (filename,'w',encoding='utf-8') as f:
            json.dump(tasks,f,indent=4)
    except IOError as e:
        print(f"error saving file: {e}")

def add (description:str):
    tasks = load_json()
    if not tasks:
        newid = 1
    else:
        newid = (max(sorted(tasks)) + 1)
    newtask = task(newid,description,"todo")
    tasks[newid] = newtask.__dict__
    print(f"{description} has been added to task with id:{newid}")
    save_json(tasks)

def update(id:int,newdescription:str):
    tasks = load_json()
    try:
        if(id in tasks):
            tasks[id]["Description"] = newdescription
            print(f"task id:{id} has been changed to {newdescription}")
    except KeyError:
        print("task id not found")
    save_json(tasks)
    
def delete(id:int):
    tasks = load_json()
    try:
        if(id in tasks):
            del tasks[id]
            print(f"task id:{id} has been deleted from tasks")
    except id not in tasks:
        print("task id not found")
    save_json(tasks)

def mark_in_progress(id:int):
    tasks = load_json()
    try:
        if(id in tasks):
            tasks[id]["Status"] = "in-progress"
            print(f"task id:{id} has been marked as in-progress")
    except KeyError:
        print("task id not found")
    save_json(tasks)

def mark_done(id:int):
    tasks = load_json()
    try:
        if(id in tasks):
            tasks[id]["Status"] = "done"
            print(f"task id:{id} has been marked as done")
    except KeyError:
        print("task id not found")
    save_json(tasks) 

def list_all():
    tasks = load_json()
    try:
        for key, value in tasks.items():
            print(f"ID: {key}, Description: {value['Description']}, Status: {value['Status']}")
    except KeyError:
        print("no tasks found")
    save_json(tasks)
def list(status:str):
    tasks = load_json()
    if status not in ["todo","in-progress","done"]:
        print("invalid status \n valid statuses are: todo, in-progress, done")
        return
    try:
        for key, value in tasks.items():
            if value['Status'] == status:
                print(f"ID: {key}, Description: {value['Description']}, Status: {value['Status']}")
            else:
                print(f"no tasks with status: {status} found")
    except KeyError:
        print("no tasks found")
    save_json(tasks)

if(len(sys.argv) < 2):
    print("no command provided")
    sys.exit(1)
command = sys.argv[1]
if command == "add":
    if(len(sys.argv) < 3):
        print("no description provided")
        sys.exit(1)
    description = sys.argv[2]
    add(description)
elif command == "update":
    if(len(sys.argv) < 4):
        print("no id or description provided")
        sys.exit(1)
    id = int(sys.argv[2])
    newdescription = sys.argv[3]
    update(id,newdescription)
elif command == "delete":
    if(len(sys.argv) < 3):
        print("no id provided")
        sys.exit(1)
    id = int(sys.argv[2])
    delete(id)
elif command == "mark-in-progress":
    if(len(sys.argv) < 3):
        print("no id provided")
        sys.exit(1)
    id = int(sys.argv[2])
    mark_in_progress(id)
elif command == "mark-done":
    if(len(sys.argv) < 3):
        print("no id provided")
        sys.exit(1)
    id = int(sys.argv[2])
    mark_done(id)
elif command == "list-all":
    list_all()
elif command == "list":
    if(len(sys.argv) < 3):
        print("no status provided")
        sys.exit(1)
    status = sys.argv[2]
    list(status)
else:
    print("invalid command")

    sys.exit(1)

