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
            add_task(tasks, input[2])

        #deleting tasks
        elif input[1] == "delete":
            delete_task(tasks, input[2])

        #updating tasks
        elif input[1] == "update":
            update_task(tasks, input[2], input[3])

        #marking tasks
        else:
            status = input[1][5:]
            mark_task(tasks, input[2], status)
        
        #update json file
        with open("tasks.json", "w") as f:
            json.dump(tasks, f, indent = 2)


main()

