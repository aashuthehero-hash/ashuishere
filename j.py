import json
from datetime import datetime

class Task:
    def __init__(self, id, name, status="pending", created=None):
        self.id = id 
        self.name = name 
        self.status = status 
        self.created = created or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
class Todo:
    def __init__(self):
        self.tasks = []
        self.data_file = "todo.json"
        self.load_task()
        
    def load_task(self):
        try:
            with open(self.data_file, "r") as f:
                data = json.load(f)
                self.tasks = [
                    (Task(t["id"], t["name"], t["status"], t["created"]))
                    for t in data
                    ]
        except FileNotFoundError:
            self.tasks = []
    
    def save_task(self):
        with open(self.data_file, "w") as f:
            json.dump([t.__dict__ for t in self.tasks],f, indent=2)

    def add(self, task):
        if not self.tasks:
            task.id = 1
        else:
            task.id = max([t.id for t in self.tasks]) + 1
            self.tasks.append(task)

    def list_task(self):
        for i in self.tasks:
            print(f"{i.id}  {i.name}  {i.status}  {i.created}")
        
        total_task = len(self.tasks)
        completed_task = len([task for task in self.tasks if task.status == "completed" ])
        pending_task = total_task - completed_task 
        print(f"Total Task:{total_task} Completed_Task:{completed_task}, pending_task:{pending_task}")


    def complete_task(self, task_id):
        for i in self.tasks:
            if i.id == task_id:
                i.status = "completed"
                return "✅ task is successfully updated as complete"
        return "the task_id is not in the list"

    def delete_task(self, task_id):
        for i in self.tasks:
            if i.id == task_id:
                self.tasks = list([i for i in self.tasks if i.id != task_id])
                return "✅ task is succesfully deleted"
        return "the task_id is not in the list"

def show_menu():
    """Display menu"""
    print("\n" + "="*40)
    print("📝 TODO APP")
    print("="*40)
    print("1. add    - Add a new task")
    print("2. view   - View all tasks")
    print("3. update - Mark task as done")
    print("4. delete - Delete a task")
    print("5. exit   - Exit app")
    print("="*40)

def main():
    todo = Todo()
    show_menu()
    while True:
        action = input("enter the action(add, update, delete, view, exit):").lower()
        if action == 'add':
            name = input("enter the name of the task:")
            todo.add(Task(0, name))
            todo.save_task()
            print("task is succesfully added✅!")

        

        elif action == "update":
            try:
                task_id = int(input("enter the task_id you want to delete:"))
                result = todo.complete_task(task_id)
                print(result)
                todo.save_task()
            except ValueError:
                print("Please enter a valid ID!")
        
        elif action == "delete":
            try:
                task_id = int(input("enter the task_id you want to delete"))
                result = todo.delete_task(task_id)
                print(result)
                todo.save_task()
            except ValueError:
                print("Please enter a valid ID!")
        
        elif action == "view":
            todo.list_task()
        
        elif action == "exit":
            print("goodbye!")
            break
main()
            
            