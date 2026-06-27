my_tasks = []
while True:
    task = input("Enter a task (or type 'done' to finish): ")
    if task.lower() == "done":
        break
    my_tasks.append(task)
print("Your tasks:", my_tasks)