from datetime import datetime as dt

def isValidOp(input: list):
    """
    Returns True if the user's input is a valid operation, and False otherwise.
    
    Args:
        input: A list containing the arguments provided by the user, starting at input[1] (input is the direct result of sys.argv function called during app startup, and thus input[0] does not contain relevant information).
    """

    if len(input) < 2:
        return False

    first_op = input[1].casefold()
    if first_op not in {"list", "add", "delete", "update", "mark-done", "mark-in-progress"}:
        return False

    try:
        second_op = input[2]
    except IndexError:
        if first_op == "list":
            return True
        return False

    if first_op != "update" and len(input) > 3:
        return False

    if first_op == "list":
        if second_op.casefold() not in {"done", "todo", "in-progress"}:
            return False
        return True
    elif first_op == "add":
        return True
    elif first_op in {"delete", "mark-done", "mark-in-progress", "update"}:
        try:
            #If we can't cast the second argument to an int, then it is not a number and is therefore invalid.
            int(second_op)
        except ValueError:
            return False

        if first_op != "update" or len(input) == 4:
            return True
        return False
   

def list_tasks(tasks: dict, list_status: str =None) -> None:
    """
    Lists all tasks of a specified status, or all tasks if no status is specified.

    Args:
        tasks: A dictionary of tasks.
        list_status: The status of the tasks to be listed. Defaults to None, in which case all tasks will be listed.
    """

    if len(tasks) == 0:
        print("\nThere are no tasks to list. Create a task!\n")
        return
    
    if not list_status:
        print()
        for task in tasks.values():
            print(f'Task {task["id"]}: {task["description"]}')
        print()
    else:
        valid_tasks = [tasks[task_id] for task_id in tasks if tasks[task_id]["status"] == list_status]

        if len(valid_tasks) == 0:
            print(f"\nThere are no tasks with the {list_status} status to list.\n")
        else:
            print()
            for task in valid_tasks:
                print(f'Task {task["id"]}: {task["description"]}')
            print()


def add_task(tasks: dict, desc: str) -> None:
    """
    Creates a task and adds it to current table of tasks. Prints a statement indicating success and the task's id.

    Args:
        tasks: The current table of tasks.
        desc:: The description for the task to be created.
    """

    id = int(max(tasks.keys(), key = int, default = 0)) + 1
    new_task = {"id" : id,
                "description" : desc,
                "status" : "todo",
                "createdAt" : dt.now().strftime("%A, %B %d, %Y at %I:%M %p"),
                "updatedAt" : None
                }

    tasks[str(id)] = new_task
    print(f'\nTask added successfully (ID: {id}).\n')


def delete_task(tasks: dict, task_id: str) -> None:
    """
    Deletes task with task id 'task_id' from the current table of tasks. If no task with 'task_id' exists, then no change to the tasks occur.

    Args:
        tasks: The current table of tasks.
        task_id: The task id of the task to be deleted.
    """

    res = tasks.pop(task_id, None)
    if not res:
        print(f'\nThere is no task with id {task_id} to delete.\n')


def update_task(tasks: dict, task_id: str, new_desc: str) -> None:
    """
    Updates the description of task with task id 'task_id' in the current table of tasks, as well as the updatedAt field. If no task with 'task_id' exists or if the new description is the same as the old description, then no change to the tasks occur.

    Args:
        tasks: The current table of tasks.
        task_id: The task id of the task to be updated.
        new_desc: The new description for the updated task.
    """
    if task_id not in tasks:
        print(f'\nThere is no task with id {task_id} to update.\n')
    elif tasks[task_id]["description"] == new_desc:
        print(f'\nThe new description is the same as the current description for this task.\n')
    else:
        tasks[task_id]["description"] = new_desc
        tasks[task_id]["updatedAt"] = dt.now().strftime("%A, %B %d, %Y at %I:%M %p")


def mark_task(tasks: dict, task_id: str,  new_status: str) -> None:
    """
    Changes the status of the task with task id 'task_id' to 'new_status'. If there is no task with id 'task_id' or 'new_status' is the same as the task's current status, nothing occurs.

    Args:
        tasks: The current table of tasks.
        task_id: The task id of the task to be updated.
        status: The new status for the task being marked.
    """

    if task_id not in tasks:
        print(f'\nThere is no task with id {task_id} to mark.\n')
    elif tasks[task_id]["status"] == new_status:
        print(f'\nThe new status is the same as the current description for this task.\n')
    else:
        tasks[task_id]["status"] = new_status
