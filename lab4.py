taskNum = int(input("Enter number of tasks: "))

mainDict = {}

maxDep = 0

for i in range(taskNum):
    taskName = input("Enter task name: ")
    mainDict[taskName] = []
    depNum = int(input("How many dependencies for " + taskName + ": "))
    if depNum > maxDep:
        maxDep = depNum
    for j in range(depNum):
        depName = input("Enter dependency " + str(j+1) + ": ")
        mainDict[taskName].append(depName)
    print()

print("\nTASK STRUCTURE:\n")

for key, value in mainDict.items():
    print(key + " -> " + str(value))


print("\nINITIAL TASKS (no dependencies):\n")
initialTasks = []
for key, value in mainDict.items():
    if len(value) == 0:
        initialTasks.append(key)
if len(initialTasks) == 0:
    print("None")
else:
    for task in initialTasks:
        print(task)

print("\nEXECUTION ORDER:\n")

if len(initialTasks) == 0:
    print("No task can be started.")

executionCount = 0
executedTasks = []
for i in range(0, maxDep+1):
    for key, value in mainDict.items():
        if i == 0 and len(value) == 0:
            executedTasks.append(key)
            print(key)
            executionCount += 1
            mainDict.pop(key)
            break
        elif len(value) == i:
            canExecute = True
            for task in value:
                if task not in executedTasks:
                    canExecute = False
            if canExecute:
                executedTasks.append(key)
                print(key)
                executionCount += 1
                mainDict.pop(key)
                break
if executionCount < taskNum:
    print("ERROR: Circular dependency detected!\nThese tasks could not be completed:")
    for key, value in mainDict.items():
        print(key)
