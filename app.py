from core.modules import storage, ui_components as ui
from core.modules import validators, services
from core.modules import main as appx, error_handling as error


def app():
    """Main application loop for task manager."""
    while True:
        ui.clear_screen()
        ui.show_menu()
        try:
            choice = int(input("\nEnter your choice (0-5): "))
            validators.validate_menu_choice(choice)

            if choice == 0:
                ui.green()
                print("Exiting the program. Goodbye!")
                ui.reset()
                break

            elif choice == 1:
                ui.cyan()
                print("Add a task....")
                ui.green()
                task_title = input("Enter task title: ")
                task_priority = input("Enter task priority: (low/mid/high): ")
                appx.add_a_task(task_title, task_priority)
                ui.reset()
                ui.pause_menu()

            elif choice == 2:
                ui.cyan()
                ui.show_options_banner("Showing all tasks")
                ui.green()
                appx.show_all_tasks()
                ui.reset()
                ui.pause_menu()

            elif choice == 3:
                ui.cyan()
                ui.show_options_banner("Completing task")
                ui.white()
                appx.show_all_tasks()
                print("Select a task id from your tasks:")
                ui.green()
                task_id = int(input("Enter task ID to complete: "))
                appx.complete_a_task(task_id)
                ui.reset()
                ui.pause_menu()

            elif choice == 4:
                ui.cyan()
                ui.show_options_banner("Deleting task")
                ui.white()
                appx.show_all_tasks()
                ui.green()
                task_id = int(input("Enter task ID to delete: "))
                deleted_task = services.process_delete(task_id)
                print(f"✅ Task '{deleted_task['title']}' deleted!")

                if input("Undo delete? (yes/no): ").lower() == "yes":
                    if services.undo_delete():
                        print("♻️ Task recovered successfully!")
                storage.save_data_in_json(storage.tasks)
                ui.reset()
                ui.pause_menu()

            elif choice == 5:
                ui.cyan()
                ui.show_options_banner("Showing high priority tasks")
                ui.green()
                appx.show_high_priority_tasks()
                ui.reset()
                ui.pause_menu()
        
        except ValueError as ve:
            ui.red()
            print(ve)
            ui.reset()
            ui.pause_menu()
        except Exception:
            error.handle_exception()
            ui.reset()
            ui.pause_menu()


if __name__ == "__main__":
    app()
