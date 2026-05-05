
TaskList =[]
TasksAppend = int(input("How many tasks do you append ?"))
TheImportantTasks = ["Studying","Programming","GYM"]

while True :

    task = input("What is the task do you want to append ?")

    if task in TheImportantTasks or task in TaskList   :

        print("The task already exists")

    elif task == "":
        print("you must add string not leave it empety")

    else:

        TaskList.append(task)
        print(TaskList)
    
    if len(TaskList) == TasksAppend:

        break

TheImportantTasks.extend(TaskList)

TaskInput = input("Do you need to delete any task [Yes,No]?")

if TaskInput == "Yes":

    t = input("What is The task do you delete ?")

    if t in TheImportantTasks  :

        TheImportantTasks.remove(t)

        print(f"We Will delete The {t} and your tasks are \n{TheImportantTasks}")
    
    else :

        print("This task does not exist")
else :

    print(f"okay we dont delete any tasks \nTasks today are {TheImportantTasks}")


The_Importance_Of_Tasks ={
    "Studying" : "100%",
    "GYM" : "60%",
    "Programming" :"100%"
}
  
for s in list(The_Importance_Of_Tasks) :
    
    if t ==s :
        The_Importance_Of_Tasks.pop(s)
        print("The importance of tasks are <= --")
        print(The_Importance_Of_Tasks)



































