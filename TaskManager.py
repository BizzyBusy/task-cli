import heapq as hq
from Task import *
class TaskManager:
    """Handles the creation, tracking, and deletion of user-inputted tasks.

        Attributes:
            table: A dictionary containing all active tasks.
            id_avail: A minheap that keeps track of previously used and now available ids between 1 and the 'max_id'.
            max_id: The largest id currenly being used.
            todo_set: Set containing ids of all active 'todo' status tasks.
            in_progress_set: Set containing ids of all active 'in-progress' status tasks.
            done_set: Set containing ids of all active 'done' status tasks.
    """

    def __init__(self) -> None:
        """
        Instantiates a dictionary to keep track of tasks.
        """
        self.table = dict()
        self.id_avail = []
        hq.heapify(self.id_avail)
        self.max_id = 0
        self.done_set = set()
        self.todo_set = set()
        self.in_progress_set = set()

    def delete_task(self, task_id: int) -> None:
        """
        Deletes the task with task id 'task_id' from the list and sets of valid tasks. If there is no task with id 'task_id', then nothing happens.

        Args:
            task_id: The id of the task to be removed.
        """

        task = self.table.pop(task_id, None)
        if task:
            hq.heappush(self.id_avail, task_id)
            
            if task.status == "todo":
                self.todo_set.discard(task_id)
            elif task.status == "in-progress":
                self.in_progress_set.discard(task_id)
            else:
                self.done_set.discard(task_id)
                


    def create_task(self, desc: str) -> None:
        """
        Creates a user-requested task and enters said task into the table of tasks.

        Args:
            desc: The description describing the new task.
        """
        task_id = 0
        if not self.id_avail:
            self.max_id += 1
            task_id = self.max_id
        else:
            task_id = hq.heappop(self.id_avail)

        task = Task(task_id, desc)

        self.todo_set.add(task_id)
        self.table[task_id] = task

    def update_task(self, task_id: int, new_desc: str) -> None:
        """
        Updates the description of the task with task id 'task_id'. If 'new_desc' is the same as the current description of the aforementioned task, then no update is done and the 'updated_at' attribute of the task stays the same. Otherwise, the description is updated and the 'updated_at' attribute is updated to the time the update was done. 

        Args:
            task_id: The task id of the task the user wants to change the description of.
            new_desc: The new description to replace the old description of the task with id 'task_id'.
        """

        if task_id not in self.table or self.table[task_id].description == new_desc :
            return 
        else:
            self.table[task_id].description = new_desc
            self.table[task_id].updated_at = dt.now().strftime("%A, %B %d, %Y at %I:%M %p")

    def mark_task(self, task_id: int, new_status: str) -> None:
        """
        Changes the status of task with task id 'task_id' to 'new_status' (either in-progress or done).

        Args:
            task_id: The task id of the task to change the status of.
            new_status: The new status for the task with id 'task_id'.
        """

        if task_id not in self.table or self.table[task_id].status == new_status:
            return
        else:
            task = self.table[task_id]
            old_status = task.status
            if old_status == "todo":
                self.todo_set.remove(task_id)
            elif old_status == "in-progress":
                self.in_progress_set.remove(task_id)
            else:
                self.done_set.remove(task_id)

            if new_status == "done":
                self.done_set.add(task_id)
            else:
                self.in_progress_set.add(task_id)

            task.status = new_status

    def list_task(self, list_status: str =None) -> None:
        """
        Lists all tasks of a specified status, or all tasks if no status is specified.

        Args:
            list_status: The status of the tasks to be listed. Defaults to None, in which case all tasks will be listed.
        """

        if len(self.table) == 0:
            print("\nThere are no tasks to list. Create a task!")
            return
        
        temp = None
        if not list_status:
            temp = self.table
        elif list_status == "todo":
            temp = self.todo_set
        elif list_status == "in-progress":
            temp = self.in_progress_set
        else:
            temp = self.done_set

        if len(temp) == 0:
            print(f"\nThere are no tasks in the {list_status} category to list.")

        print()
        for task_id in temp:
            task = self.table[task_id]
            print(f'Task {task.id}: {task.description}')
        print()
