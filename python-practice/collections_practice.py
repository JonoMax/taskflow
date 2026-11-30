# A list of strings
names = ["Learn Git", "Learn Python", "Learn Postgres"]

print(names[0])
print(len(names)) # Count how many items are in the list

names.append("Learn React") # Add to list

for name in names:
    print(f"Task: {name}")

# A dictionary: one task
task = {
    "id": 1,
    "title": "Learn Python",
    "Status": "In Progress"
}

print(task["title"])
task["Status"] = "Completed"
print(task)