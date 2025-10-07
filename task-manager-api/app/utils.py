def find_task(task_id):
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None

# This will throw NameError: tasks is not defined
