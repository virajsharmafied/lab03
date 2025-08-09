def add_task(l, n):
    l.append({"name": n, "completed": False})
    return l

def list_pending(l):
    return list(filter(lambda x: not x["completed"], l))

def complete_all(l):
    return list(map(lambda x: {"name": x["name"], "completed": True}, l))

def search_tasks(l, k):
    return list(filter(lambda x: k.lower() in x["name"].lower(), l))

tasks = []
tasks = add_task(tasks, "Buy groceries")
tasks = add_task(tasks, "Finish assignment")
tasks = add_task(tasks, "Call friend")

print("Pending Tasks:", list_pending(tasks))

tasks = complete_all(tasks)

print("Search Result:", search_tasks(tasks, "call"))
