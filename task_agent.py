tasks = []

def add_task(task):
    tasks.append(task)
    return f"Task '{task}' added."

def get_tasks():
    return tasks