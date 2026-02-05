#!/usr/bin/env python3
"""
Tests for the Todo App - Phase I: In-Memory Python Console Application
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from todo_app import TodoApp, Task


def test_basic_functionality():
    """Test basic functionality of the TodoApp."""
    print("Testing basic functionality...")

    # Create a new app instance
    app = TodoApp()

    # Test adding a task
    task1 = app.add_task("Test task 1", "This is a test task")
    assert task1.id == 1
    assert task1.title == "Test task 1"
    assert task1.description == "This is a test task"
    assert task1.completed == False

    # Test adding another task
    task2 = app.add_task("Test task 2")
    assert task2.id == 2
    assert task2.title == "Test task 2"
    assert task2.description == ""
    assert task2.completed == False

    # Test getting all tasks
    all_tasks = app.get_all_tasks()
    assert len(all_tasks) == 2
    assert all_tasks[0].id == 1
    assert all_tasks[1].id == 2

    # Test getting a specific task
    retrieved_task = app.get_task(1)
    assert retrieved_task is not None
    assert retrieved_task.title == "Test task 1"

    # Test marking as complete
    success = app.mark_complete(1)
    assert success == True
    assert app.get_task(1).completed == True

    # Test getting completed tasks
    completed_tasks = app.get_completed_tasks()
    assert len(completed_tasks) == 1
    assert completed_tasks[0].id == 1

    # Test getting pending tasks
    pending_tasks = app.get_pending_tasks()
    assert len(pending_tasks) == 1
    assert pending_tasks[0].id == 2

    print("PASS: Basic functionality tests passed!")


def test_update_functionality():
    """Test updating tasks."""
    print("Testing update functionality...")

    app = TodoApp()
    task = app.add_task("Original title", "Original description")

    # Update title
    success = app.update_task(task.id, title="Updated title")
    assert success == True
    assert app.get_task(task.id).title == "Updated title"

    # Update description
    success = app.update_task(task.id, description="Updated description")
    assert success == True
    assert app.get_task(task.id).description == "Updated description"

    # Update completion status
    success = app.update_task(task.id, completed=True)
    assert success == True
    assert app.get_task(task.id).completed == True

    # Update multiple fields at once
    success = app.update_task(task.id, title="Final title", description="Final description", completed=False)
    assert success == True
    updated_task = app.get_task(task.id)
    assert updated_task.title == "Final title"
    assert updated_task.description == "Final description"
    assert updated_task.completed == False

    print("PASS: Update functionality tests passed!")


def test_delete_functionality():
    """Test deleting tasks."""
    print("Testing delete functionality...")

    app = TodoApp()
    task1 = app.add_task("Task 1", "Description 1")
    task2 = app.add_task("Task 2", "Description 2")

    # Verify both tasks exist
    assert len(app.get_all_tasks()) == 2

    # Delete first task
    success = app.delete_task(task1.id)
    assert success == True
    assert app.get_task(task1.id) is None
    assert len(app.get_all_tasks()) == 1

    # Try to delete non-existent task
    success = app.delete_task(999)
    assert success == False

    print("PASS: Delete functionality tests passed!")


def test_edge_cases():
    """Test edge cases and error handling."""
    print("Testing edge cases...")

    app = TodoApp()

    # Test adding task with empty title (should raise ValueError)
    try:
        app.add_task("")
        assert False, "Expected ValueError for empty title"
    except ValueError:
        pass  # Expected

    # Test adding task with whitespace-only title (should raise ValueError)
    try:
        app.add_task("   ")
        assert False, "Expected ValueError for whitespace-only title"
    except ValueError:
        pass  # Expected

    # Test updating task with empty title (should raise ValueError)
    task = app.add_task("Valid task", "Valid description")
    try:
        app.update_task(task.id, title="")
        assert False, "Expected ValueError for empty title during update"
    except ValueError:
        pass  # Expected

    # Test updating non-existent task (should return False)
    success = app.update_task(999, title="New title")
    assert success == False

    # Test marking complete/incomplete for non-existent task (should return False)
    success = app.mark_complete(999)
    assert success == False

    success = app.mark_incomplete(999)
    assert success == False

    print("PASS: Edge cases tests passed!")


def test_task_serialization():
    """Test task serialization to/from dict."""
    print("Testing task serialization...")

    # Create a task
    original_task = Task(1, "Test title", "Test description", False)

    # Convert to dict
    task_dict = original_task.to_dict()
    assert task_dict["id"] == 1
    assert task_dict["title"] == "Test title"
    assert task_dict["description"] == "Test description"
    assert task_dict["completed"] == False

    # Create from dict
    new_task = Task.from_dict(task_dict)
    assert new_task.id == 1
    assert new_task.title == "Test title"
    assert new_task.description == "Test description"
    assert new_task.completed == False

    print("PASS: Task serialization tests passed!")


def run_all_tests():
    """Run all tests."""
    print("Running all tests...\n")

    test_basic_functionality()
    test_update_functionality()
    test_delete_functionality()
    test_edge_cases()
    test_task_serialization()

    print("\nAll tests passed!")


if __name__ == "__main__":
    run_all_tests()