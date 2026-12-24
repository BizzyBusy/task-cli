import unittest
import helper
from TaskManager import *

class TestCheckerMethod(unittest.TestCase):
    """
    Tests the correctness of the helper function isValidOp.
    """

    def test_no_args(self):
        """
        Testing that isValidOp correctly detects when no arguments are provided."""

        input = [""]

        res = helper.isValidOp(input)

        self.assertFalse(res, "An input was falsely detected.")

    def test_single_arg(self):
        """
        Testing that isValidOp correctly detects the "list" operation as the only valid single argument.
        """
            
        single_args = ["list", "add", "update", "delete", "mark-done", "mark-in-progress", "hello", " hello", "", " ", "1"]

        for arg in single_args:
                self.assertEqual(helper.isValidOp(["", arg]), arg == "list", f'The single argument "{arg}" is incorrectly passed as valid.')

    def test_add_valid(self):
        """
        Testing that isValidOp correctly detects a valid add operation.
        """

        bank = ["1", "task", "", " ", "hello ", " hello", " hello ", "@", "hello    world", "list"]

        for second_arg in bank:
            self.assertTrue(helper.isValidOp(["", "add", second_arg]), f'The second argument "{second_arg}" led to the add operation incorrectly failing, despite being valid in length.')

        input = ["", "add", "", "  "]
        self.assertFalse(helper.isValidOp(input), 'Invalid input length.')


    def test_delete_mark_valid(self):
        """
        Testing that isValidOp correctly detects valid delete and mark operations.
        """

        op_bank = ["delete", "mark-done", "mark-in-progress"]

        for op in op_bank:
            self.assertTrue(helper.isValidOp(["", op, "1"]), f'Following argument must be a number.')

            self.assertFalse(helper.isValidOp(["", op, "1", " ", " "]), f'"{op}" operation takes only one additional argument. ')


        bank = ["task", "", " ", "hello ", " hello", " hello ", "@", "hello    world" "list"]
        for second_arg in bank:
            for op in op_bank:
                self.assertFalse(helper.isValidOp(["", op, second_arg]), "Following argument must be a number.")
        

    def test_update_valid(self):
        """
        Testing that isValidOp correctly detects a valid update operation.
        """

        input = ["", "update", "1"]
        self.assertFalse(helper.isValidOp(input), 'Two arguments must follow the "update" argument.')

        bank = ["task", "", " ", "hello ", " hello", " hello ", "@", "hello    world", "list"]
        for second_arg in bank:
            self.assertFalse(helper.isValidOp(["", "update", second_arg, second_arg]), "Second argument must be a number.")

        bank.append("1")
        for second_arg in bank:
            self.assertTrue(helper.isValidOp(["", "update", "1", second_arg]), "Second argument must be a number, and third argument can be anything.")

        self.assertFalse(helper.isValidOp(["", "update", "1", " hi ", " "]), '"update" operation takes exactly 2 additional arguments.')


    def test_list_valid(self):
        """
        Testing that isValidOp correctly detects valid list operations.
        """

        bank = ["task", "", " ", "hello ", " hello", " hello ", "@", "hello    world", "list", "1"]
        for second_arg in bank:
            self.assertFalse(helper.isValidOp(["", "list", second_arg]), 'If an argument after "list" is entered, it must be one of the following: "done" "todo", "in-progress.')

        second_args = ["done", "todo", "in-progress"]

        for arg in second_args:
            self.assertTrue(helper.isValidOp(["", "list", arg]), 'If an argument after "list" is entered, it must be one of the following: "done" "todo", "in-progress.')

            self.assertFalse(helper.isValidOp(["", "list", arg, "a"]), '"list" operation takes exactly 1 optional argument.')

        

class TestTaskManagerMethods(unittest.TestCase):
    """
    Tests the correctness of Task methods/operations to ensure expected results.
    """

    def test_correct_id(self):
        """
        Testing to ensure the id of a newly created task is correctly assigned.
        """
        manager = TaskManager()
        manager.create_task("Buy groceries.")
        self.assertTrue(len(manager.table) == 1, "A task wasn't entered into the task table")
        self.assertTrue(manager.max_id == 1, "The max id was not updated")
        self.assertTrue(1 in manager.table.keys(), "The id of the task wasn't set to 1 despite being the first task created.")
        
        manager.delete_task(1)
        self.assertTrue(len(manager.table) == 0, "The task wasn't removed from the table.")
        self.assertTrue(manager.max_id == 1, "The max id was incorrectly reduced.")

        manager.create_task("Mow the lawn.")
        self.assertTrue(manager.max_id == 1, "The max id was incorrectly increased past 1 despite id 1 being available.")
        self.assertTrue(1 in manager.table.keys(), "The id of the task wasn't set to 1 despite 1 being available.")

        manager.create_task("Walk the dog.")
        self.assertTrue(2 in manager.table.keys(), "The id of the newest task wasn't set to new max id of 2.")
        self.assertTrue(manager.max_id == 2, "The max id was not increased to 2 despite having two active tasks and id 1 being used currently.")

        manager.delete_task(1)
        manager.create_task("Reading a book.")
        self.assertTrue(1 in manager.table.keys(), "The id of the newest task wasn't set to the next available id of 1.")
        self.assertTrue(manager.max_id == 2, "The max id incorrectly increased despite having two active tasks and id 1 being used currently.")


    def test_update_task(self):
        """
        Tests that update times and descriptions for updated tasks are correctly updated.
        """

        m = TaskManager()
        m.create_task("Buy groceries.")
        t1 = m.table[1]

        new_desc = "Buy groceries."
        old_time = t1.updated_at
        m.update_task(1, new_desc)
        self.assertTrue(old_time == None, "The task's update time was incorrectly changed despite no description change.")

        new_desc = "Buy groceries and walk the dog."
        m.update_task(1, new_desc)
        new_time = t1.updated_at
        self.assertTrue(old_time != new_time, "The task's update time was updated to the time the update occurred.")
        self.assertTrue(t1.description == new_desc, f'Current description: {t1.description}, requested description: {new_desc}')

        old_time = new_time
        m.update_task(0, "Read a book.")
        new_time = t1.updated_at
        self.assertTrue(old_time == new_time, "A task was updated despite a non-active task id being provided.")
        self.assertTrue(t1.description != "Read a book.", "A task's description was incorrectly updated despite an invalid id being provided.")


    def test_mark_task(self):
        """
        "Tests that status of tasks are correctly updated and listings reflect changes.
        """

        m = TaskManager()
        m.create_task("Buy groceries.")
        t = m.table[1]
        self.assertTrue(t.status == "todo", f"The task isn't initialized to the starting status of 'todo'. It is instead {t.status}.")
        self.assertTrue(1 in m.todo_set, "The task's id is not in the todo set.")

        m.mark_task(1, "done")
        self.assertTrue(t.status == "done", f"The task's status is not correctly updated to 'done'. It is instead {t.status}.")
        self.assertTrue(1 in m.done_set, "The task's id is not in the done set.")
        self.assertFalse(1 in m.todo_set, "The task's id is incorrectly still in the todo set.")

        m.mark_task(1, "in-progress")
        self.assertTrue(t.status == "in-progress", f"The task's status is not correctly updated to 'in-progress'. It is instead {t.status}.")
        self.assertFalse(1 in m.done_set, "The task's id is incorrectly still in the done set.")

        m.delete_task(1)
        self.assertFalse(1 in m.in_progress_set, "The task's id is incorrectly still in a set when it is deleted.")


if __name__ == '__main__':
    unittest.main()
