# Task Tracker CLI

A lightweight task tracking program that runs in the terminal. The program supports adding, deleting, updating, marking, and listing tasks.

## Features
- Adding a task with a description
- Deleting a task
- Updating a task's description
- Marking a task with a new status
- Listing all tasks or tasks by their status
- Persist tasks between executions by using JSON storage

## Requirements
- Python 3.13+
- No external runtime dependencies

## Installation
Clone the repository:
```
https://github.com/username/task_tracker.git`  
cd task-cli
```  

Install:  
```
pip install .
```

## Usage  
### Add a task:  
```
$ task-cli add "Buy groceries"

Task added successfully (ID: 1).

$ task-cli add "Read a book"

Task added successfully (ID: 2).
```  

### Update a task:
```
$ task-cli update 1 "Walk the dog"
```

### Mark a task:
```
$ task-cli mark-in-progress 1

$ task-cli mark-done 2
```

### List all tasks:
```
$ task-cli list

Task 1: Walk the dog
Task 2: Read a book 
```

### List tasks by status:
```
$ task-cli list in-progress

Task 1: Walk the dog

$ task-cli list done

Task 2: Read a book
```

### Delete a task:
```
$ task-cli delete 1
```

## Data Storage
Tasks are persisted locally in a `tasks.json` file within the directory where a command is ran. This JSON file is generated automatically if it does not exist in the directory where said command is ran.







