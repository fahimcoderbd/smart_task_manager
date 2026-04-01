import copy
from core.modules import storage, validators


def gen_id():
    """Generate a new task ID based on the maximum existing ID."""
    if not storage.tasks:
        return 0
    return max(task['id'] for task in storage.tasks) + 1


def add_to_tasks(title, priority):
    """Add a new task to storage."""
    storage.undo_stack.append(copy.deepcopy(storage.tasks))
    
    new_id = gen_id()
    storage.tasks.append({
        'id': new_id,
        'title': title,
        'priority': priority.lower(),
        'completed': False
    })
    
    storage.save_data_in_json(storage.tasks)


def show_tasks_data():
    """Display all tasks."""
    for task in storage.tasks:
        show_custom_task_data(task)


def show_custom_task_data(data):
    """Display a single task with formatted output."""
    status = "✅ Completed" if data["completed"] else "❌ Not Completed"
    print(f"Task ID: {data['id']} | Task: {data['title']} | Priority: {data['priority']} | Status: {status}")


def complete_task(task_id):
    """Mark a task as completed by ID."""
    for task in storage.tasks:
        if str(task["id"]) == str(task_id):
            validators.validate_existing_data(task["completed"], "task already completed")
            storage.undo_stack.append(copy.deepcopy(storage.tasks))
            task["completed"] = True
            storage.save_data_in_json(storage.tasks)
            print(f"✅ Task {task_id} completed successfully!")
            return
    
    raise ValueError("Task not found, Add a new task!")


def process_delete(task_id):
    """Delete a task by ID."""
    for i, task in enumerate(storage.tasks):
        if str(task["id"]) == str(task_id):
            storage.undo_stack.append(copy.deepcopy(storage.tasks))
            deleted_task = storage.tasks.pop(i)
            storage.save_data_in_json(storage.tasks)
            return deleted_task
        
    raise ValueError("Task not found!")


def undo_delete():
    """Restore the previous state from undo stack."""
    if len(storage.undo_stack) > 1:
        storage.tasks.clear()
        storage.tasks.extend(storage.undo_stack.pop())
        storage.save_data_in_json(storage.tasks)
        return True
    return False


def display_high_priority_tasks():
    """Display all high priority tasks."""
    high_priority_tasks = [task for task in storage.tasks if task['priority'].lower() == 'high']
    validators.validate_empty_data(high_priority_tasks, "High priority tasks")
    
    for task in high_priority_tasks:
        show_custom_task_data(task)
