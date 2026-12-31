tasks = []
task = ""

while task != "done":
    task = input("Task: ")
    if task != "done":
        tasks.append(task)

report = f"Tasks: {tasks}\nCount: {len(tasks)}"

with open("tasks.txt", "w") as file:
    file.write(report)

print(report)
