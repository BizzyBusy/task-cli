import sys
from helper import *
import json

input = sys.argv

def main():
    if not isValidOp(input):
        print("\nPlease enter a valid command.\n")
    else:
        tasks = {}
        #grabbing content from json file if the file exists, otherwise create the file with an empty dict
        try:
            with open("tasks.json") as f:
                #file exists
                try:
                    tasks = json.load(f) #file exists and contains something in it
                except json.JSONDecodeError: #no content in file
                    json.dump({}, f)
        except:
            #file didn't exist, so open a new file and add empty dict to it
            with open("tasks.json", "a") as f:
                json.dump({}, f)

        #listing tasks
        if input[1] == "list":
            if len(input) == 2:
                list_tasks(tasks)
            else:
                list_tasks(tasks, input[2])
        #adding tasks
        elif input[1] == "add":
            pass


main()



# Each task should have the following properties to keep track of in a JSON file

# id: A unique identifier for the task

# description: A short description of the task

# status: The status of the task (todo, in-progress, done)

# createdAt: The date and time when the task was created

# updatedAt: The date and time when the task was last updated

