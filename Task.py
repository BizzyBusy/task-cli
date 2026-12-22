import datetime

class Task:
    """Handles creation, updating, and deletion of user-inputted tasks.

        Attributes:
            id: A unique identifier for the task.
            description: A short description of the task.
            status: The status of the task (todo, in-progress, done).
            createdAt: The date and time when the task was created.
            updatedAt: The date and time when the task was last updated. Defaults to None if no update is made.
    """

    def __init(self, description: str) -> Task:
        """
        Initializes a task with a provided description, and unique id, an initial status of "todo", the current date and time the task was made, and a default of None for [updatedAt].

        Args:
            description: A short description of the task.
        
        """
        self.id = id
        self.description = description
        self.status = "todo"
        self.createdAt = 1
        self.updatedAt = None

