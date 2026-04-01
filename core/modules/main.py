from core.modules import storage, services, validators


def add_a_task(title, priority):
    """Add a new task with validation."""
    validators.validate_empty_input(title=title, priority=priority)
    services.add_to_tasks(title, priority)
    print("✅ Task added successfully!")


def show_all_tasks():
    """Display all tasks."""
    validators.validate_empty_data(storage.tasks, "tasks")
    services.show_tasks_data()


def complete_a_task(task_id):
    """Mark a task as complete."""
    services.complete_task(task_id)


def delete_a_task(task_id):
    """Delete a task by ID."""
    services.process_delete(task_id)


def show_high_priority_tasks():
    """Display all high priority tasks."""
    validators.validate_empty_data(storage.tasks, "tasks")
    services.display_high_priority_tasks()
