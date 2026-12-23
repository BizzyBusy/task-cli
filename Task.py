from datetime import datetime as dt

class Task:
    """Represents a user-created task.

        Attributes:
            id: A unique identifier for the task.
            description: A short description of the task.
            status: The status of the task (todo, in-progress, done).
            created_at: The date and time when the task was created.
            updated_at: The date and time when the task was last updated. Defaults to None if no update is made.
    """


    def __init__(self, id, description: str) -> None:
        """
        Instantiates a task with a provided description, and unique id, an initial status of "todo", the current date and time the task was made, and a default of None for 'updated_at'.

        Args:
            id: The unique id for the task.
            description: A short description of the task.
        
        """

        self.id = id
        self.description = description
        self.status = "todo"
        self.created_at = dt.now().strftime("%A, %B %d, %Y at %I:%M %p")
        self.updated_at = None




