print("To-Do List App")

task = []


print("1.Add Tasks")
print("2.Remove Tasks")
print("3.Show All Tasks")

while True:
    option = int(input("Select your option : "))

    if option == 1:
        add_tasks = input("Add Your Tasks Here: ")
        task.append(add_tasks)
        print("Tasks added successfully.")
    elif option == 2:
        for i in task:
            print(i)
    elif option == 3:
        for i in range(len(task)):
            print(i + 1, task[i])

        task_remove = int(input("Enter tasks number : "))

        if 1 <= task_remove <= len(task):
            removed_task = task.pop(task_remove - 1)
            print(task_remove, "Tasks remove successfully.")
        else:
            print("Invalid task number!")
