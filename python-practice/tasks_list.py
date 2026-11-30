# Create a list containing 3 dictionaries
# Loop over the list with a for loop
# Print only the tasks that are not completed

tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "status": "In Progress"
    },
    {
        "id": 2,
        "title": "Learn React",
        "status": "In Progress"
    },
    {
        "id": 3,
        "title": "Learn Postgres",
        "status": "Completed"
    }
]

def get_open_tasks(tasks):
    open_tasks = []
    for task in tasks:
        if task["status"] != "Completed":
            open_tasks.append(task)
    return open_tasks


for task in get_open_tasks(tasks):
    print(f"Task {task['id']}: {task['title']} ({task['status']})")