#!/usr/bin/env python3
"""
Todo App - Phase I: In-Memory Python Console Application

Features:
- Add task
- Delete task
- Update task
- View tasks
- Mark complete / incomplete

Data Model:
- Task: id, title, description, completed
"""

import json
from typing import Dict, List, Optional


class Task:
    """Represents a single todo task."""

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def to_dict(self) -> Dict:
        """Convert task to dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data: Dict):
        """Create a Task instance from a dictionary."""
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )


class TodoApp:
    """Main Todo application with in-memory storage."""

    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task to the todo list."""
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            task_id=self.next_id,
            title=title.strip(),
            description=description.strip()
        )
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID."""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None, completed: Optional[bool] = None) -> bool:
        """Update an existing task."""
        if task_id not in self.tasks:
            return False

        task = self.tasks[task_id]

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        if completed is not None:
            task.completed = completed

        return True

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as complete."""
        if task_id in self.tasks:
            self.tasks[task_id].completed = True
            return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete."""
        if task_id in self.tasks:
            self.tasks[task_id].completed = False
            return True
        return False

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a single task by ID."""
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return list(self.tasks.values())

    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks."""
        return [task for task in self.tasks.values() if task.completed]

    def get_pending_tasks(self) -> List[Task]:
        """Get all pending (not completed) tasks."""
        return [task for task in self.tasks.values() if not task.completed]


def print_menu():
    """Print the main menu options."""
    print("\n" + "="*50)
    print("TODO APP - IN-MEMORY CONSOLE APPLICATION")
    print("="*50)
    print("1. View all tasks")
    print("2. Add task")
    print("3. Update task")
    print("4. Delete task")
    print("5. Mark task as complete")
    print("6. Mark task as incomplete")
    print("7. View completed tasks")
    print("8. View pending tasks")
    print("9. Exit")
    print("-"*50)


def get_user_choice() -> int:
    """Get and validate user choice from menu."""
    while True:
        try:
            choice = int(input("Enter your choice (1-9): "))
            if 1 <= choice <= 9:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 9.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def handle_view_all_tasks(app: TodoApp):
    """Handle viewing all tasks."""
    tasks = app.get_all_tasks()

    if not tasks:
        print("\nNo tasks found.")
        return

    print(f"\n{'ID':<3} {'Title':<20} {'Description':<20} {'Status':<10}")
    print("-" * 60)

    for task in tasks:
        status = "[X] Completed" if task.completed else "[ ] Pending"
        desc = task.description[:17] + "..." if len(task.description) > 20 else task.description
        print(f"{task.id:<3} {task.title[:17]:<20} {desc:<20} {status:<10}")


def handle_add_task(app: TodoApp):
    """Handle adding a new task."""
    print("\n--- ADD TASK ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty!")
        return

    description = input("Enter task description (optional): ").strip()

    try:
        task = app.add_task(title, description)
        print(f"Task '{task.title}' added successfully with ID {task.id}")
    except ValueError as e:
        print(f"Error: {e}")


def handle_update_task(app: TodoApp):
    """Handle updating an existing task."""
    print("\n--- UPDATE TASK ---")

    if not app.get_all_tasks():
        print("No tasks available to update.")
        return

    try:
        task_id = int(input("Enter task ID to update: "))

        task = app.get_task(task_id)
        if not task:
            print(f"No task found with ID {task_id}")
            return

        print(f"Current task: {task.title}")
        print(f"Current description: {task.description}")
        print(f"Current status: {'Completed' if task.completed else 'Pending'}")

        new_title = input(f"Enter new title (leave blank to keep '{task.title}'): ").strip()
        new_desc = input(f"Enter new description (leave blank to keep current): ").strip()
        new_status_input = input("Mark as complete? (y/n, leave blank to keep current): ").strip().lower()

        # Prepare update parameters
        update_params = {}

        if new_title:
            update_params['title'] = new_title
        if new_desc:
            update_params['description'] = new_desc
        if new_status_input == 'y':
            update_params['completed'] = True
        elif new_status_input == 'n':
            update_params['completed'] = False

        if update_params:
            if app.update_task(task_id, **update_params):
                print("Task updated successfully!")
            else:
                print("Failed to update task.")
        else:
            print("No changes were made.")

    except ValueError:
        print("Invalid input. Please enter a valid task ID.")


def handle_delete_task(app: TodoApp):
    """Handle deleting a task."""
    print("\n--- DELETE TASK ---")

    if not app.get_all_tasks():
        print("No tasks available to delete.")
        return

    try:
        task_id = int(input("Enter task ID to delete: "))

        if app.delete_task(task_id):
            print(f"Task with ID {task_id} deleted successfully!")
        else:
            print(f"No task found with ID {task_id}")
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")


def handle_mark_complete(app: TodoApp):
    """Handle marking a task as complete."""
    print("\n--- MARK TASK AS COMPLETE ---")

    if not app.get_all_tasks():
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter task ID to mark as complete: "))

        if app.mark_complete(task_id):
            print(f"Task with ID {task_id} marked as complete!")
        else:
            print(f"No task found with ID {task_id}")
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")


def handle_mark_incomplete(app: TodoApp):
    """Handle marking a task as incomplete."""
    print("\n--- MARK TASK AS INCOMPLETE ---")

    if not app.get_all_tasks():
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter task ID to mark as incomplete: "))

        if app.mark_incomplete(task_id):
            print(f"Task with ID {task_id} marked as incomplete!")
        else:
            print(f"No task found with ID {task_id}")
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")


def handle_view_completed_tasks(app: TodoApp):
    """Handle viewing completed tasks."""
    tasks = app.get_completed_tasks()

    if not tasks:
        print("\nNo completed tasks found.")
        return

    print(f"\n{'ID':<3} {'Title':<20} {'Description':<20} {'Status':<10}")
    print("-" * 60)

    for task in tasks:
        status = "[X] Completed" if task.completed else "[ ] Pending"
        desc = task.description[:17] + "..." if len(task.description) > 20 else task.description
        print(f"{task.id:<3} {task.title[:17]:<20} {desc:<20} {status:<10}")


def handle_view_pending_tasks(app: TodoApp):
    """Handle viewing pending tasks."""
    tasks = app.get_pending_tasks()

    if not tasks:
        print("\nNo pending tasks found.")
        return

    print(f"\n{'ID':<3} {'Title':<20} {'Description':<20} {'Status':<10}")
    print("-" * 60)

    for task in tasks:
        status = "[X] Completed" if task.completed else "[ ] Pending"
        desc = task.description[:17] + "..." if len(task.description) > 20 else task.description
        print(f"{task.id:<3} {task.title[:17]:<20} {desc:<20} {status:<10}")


def main():
    """Main application loop."""
    app = TodoApp()

    # Add some sample tasks for demonstration
    app.add_task("Buy groceries", "Milk, eggs, bread")
    app.add_task("Finish project", "Complete the todo app implementation")
    app.add_task("Call mom", "Check in on family")
    app.mark_complete(2)  # Mark the project as complete

    print("Welcome to the Todo App! (Phase I - In-Memory)")

    while True:
        print_menu()
        choice = get_user_choice()

        if choice == 1:
            handle_view_all_tasks(app)
        elif choice == 2:
            handle_add_task(app)
        elif choice == 3:
            handle_update_task(app)
        elif choice == 4:
            handle_delete_task(app)
        elif choice == 5:
            handle_mark_complete(app)
        elif choice == 6:
            handle_mark_incomplete(app)
        elif choice == 7:
            handle_view_completed_tasks(app)
        elif choice == 8:
            handle_view_pending_tasks(app)
        elif choice == 9:
            print("\nThank you for using the Todo App! Goodbye!")
            break


if __name__ == "__main__":
    main()