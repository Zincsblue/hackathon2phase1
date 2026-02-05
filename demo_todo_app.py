#!/usr/bin/env python3
"""
Demo script for the Todo App - Phase I: In-Memory Python Console Application
This script demonstrates all the functionality without requiring manual input.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from todo_app import TodoApp


def demo_app():
    """Demonstrate the todo app functionality."""
    print("TODO APP DEMONSTRATION")
    print("======================\n")

    # Create a new app instance
    app = TodoApp()

    print("1. Adding initial tasks...")
    task1 = app.add_task("Buy groceries", "Milk, eggs, bread, fruits")
    task2 = app.add_task("Finish project proposal", "Complete document and send to manager")
    task3 = app.add_task("Schedule meeting", "With team to discuss next sprint")
    print(f"   Added {len(app.get_all_tasks())} tasks\n")

    print("2. Viewing all tasks...")
    tasks = app.get_all_tasks()
    print(f"   {'ID':<3} {'Title':<25} {'Description':<25} {'Status':<10}")
    print("   " + "-" * 70)
    for task in tasks:
        status = "[X] Completed" if task.completed else "[ ] Pending"
        desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
        print(f"   {task.id:<3} {task.title[:22]:<25} {desc:<25} {status:<10}")
    print()

    print("3. Marking task as complete...")
    app.mark_complete(2)
    print(f"   Marked task ID {2} as complete\n")

    print("4. Viewing pending tasks...")
    pending_tasks = app.get_pending_tasks()
    print(f"   {'ID':<3} {'Title':<25} {'Description':<25} {'Status':<10}")
    print("   " + "-" * 70)
    for task in pending_tasks:
        status = "[X] Completed" if task.completed else "[ ] Pending"
        desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
        print(f"   {task.id:<3} {task.title[:22]:<25} {desc:<25} {status:<10}")
    print()

    print("5. Viewing completed tasks...")
    completed_tasks = app.get_completed_tasks()
    print(f"   {'ID':<3} {'Title':<25} {'Description':<25} {'Status':<10}")
    print("   " + "-" * 70)
    for task in completed_tasks:
        status = "[X] Completed" if task.completed else "[ ] Pending"
        desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
        print(f"   {task.id:<3} {task.title[:22]:<25} {desc:<25} {status:<10}")
    print()

    print("6. Updating a task...")
    success = app.update_task(3, title="Schedule team meeting", description="Discuss next sprint goals", completed=True)
    if success:
        updated_task = app.get_task(3)
        print(f"   Updated task ID {3}: '{updated_task.title}' - {'Completed' if updated_task.completed else 'Pending'}")
    else:
        print("   Failed to update task")
    print()

    print("7. Adding another task...")
    task4 = app.add_task("Review code", "Review pull requests from team members")
    print(f"   Added task: '{task4.title}' with ID {task4.id}\n")

    print("8. Final view of all tasks...")
    tasks = app.get_all_tasks()
    print(f"   {'ID':<3} {'Title':<25} {'Description':<25} {'Status':<10}")
    print("   " + "-" * 70)
    for task in tasks:
        status = "[X] Completed" if task.completed else "[ ] Pending"
        desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
        print(f"   {task.id:<3} {task.title[:22]:<25} {desc:<25} {status:<10}")
    print()

    print("9. Deleting a task...")
    delete_success = app.delete_task(1)
    if delete_success:
        print(f"   Deleted task with ID 1\n")
    else:
        print("   Failed to delete task\n")

    print("10. Final view after deletion...")
    tasks = app.get_all_tasks()
    print(f"   {'ID':<3} {'Title':<25} {'Description':<25} {'Status':<10}")
    print("   " + "-" * 70)
    for task in tasks:
        status = "[X] Completed" if task.completed else "[ ] Pending"
        desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
        print(f"   {task.id:<3} {task.title[:22]:<25} {desc:<25} {status:<10}")
    print()

    print("Demo completed successfully!")
    print(f"Total tasks remaining: {len(app.get_all_tasks())}")


if __name__ == "__main__":
    demo_app()