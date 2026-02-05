# Quickstart Guide: Todo App

## Prerequisites
- Python 3.7 or higher
- No external dependencies required (uses standard library only)

## Running the Application

### Direct Execution
```bash
python todo_app.py
```

### Running the Demo
```bash
python demo_todo_app.py
```

### Running Tests
```bash
python test_todo_app.py
```

## Available Commands

When the application is running, you'll see a menu with these options:

1. **View all tasks** - Displays all tasks with ID, title, description, and status
2. **Add task** - Creates a new task with a title and optional description
3. **Update task** - Modifies an existing task's title, description, or completion status
4. **Delete task** - Removes a task by its ID
5. **Mark task as complete** - Changes task status to completed
6. **Mark task as incomplete** - Changes task status to pending
7. **View completed tasks** - Shows only completed tasks
8. **View pending tasks** - Shows only pending tasks
9. **Exit** - Closes the application

## Example Usage

### Adding a Task
1. Select option 2 (Add task)
2. Enter a task title when prompted
3. Optionally enter a task description
4. The system will confirm the task was added with its assigned ID

### Updating a Task
1. Select option 3 (Update task)
2. Enter the task ID you want to update
3. Follow the prompts to update title, description, or completion status
4. The system will confirm the update

### Marking Tasks Complete/Incomplete
1. Select option 5 (Mark task as complete) or option 6 (Mark task as incomplete)
2. Enter the task ID
3. The system will confirm the status change

## Error Handling

The application gracefully handles various error conditions:
- Invalid task IDs will show an appropriate error message
- Empty or whitespace-only titles are prevented
- Invalid menu choices are caught and handled
- The application continues running after errors (no crashes)

## In-Memory Storage Behavior

- Tasks are stored only in RAM during application execution
- Data is lost when the application closes
- Sequential ID numbering begins at 1 and continues incrementally
- Maximum capacity: 1000 tasks without performance degradation