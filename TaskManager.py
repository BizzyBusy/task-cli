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

    def deleteTask(self, task_id: int) -> None:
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
            elif task.status == "in_progress":
                self.in_progress_set.discard(task_id)
            else:
                self.done_set.discard(task_id)
                


    def createTask(self, desc: str) -> None:
        """
        Creates a user-requested task and enters said task into the table of tasks.
        """
        task_id = 0
        if not self.id_avail:
            self.max_id += 1
            task_id = self.max_id
        else:
            task_id = hq.heappop(self.id_avail)

        task = Task(task_id, desc)

        self.table[task_id] = task