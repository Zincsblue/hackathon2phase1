# API Contracts: Todo App CLI Interface

## CLI Interface Specification

### Task Management Operations

#### Add Task
- **Action**: `handle_add_task(app: TodoApp)`
- **Input**:
  - title (str): Required task title (non-empty, trimmed)
  - description (str, optional): Task description (trimmed)
- **Output**: Confirmation message, new task with assigned ID
- **Error Conditions**: Empty title raises ValueError
- **State Change**: New task added to app.tasks with next available ID

#### View Tasks
- **Action**: `handle_view_all_tasks(app: TodoApp)`
- **Input**: None
- **Output**: Formatted table of all tasks with ID, title, description, and status
- **Error Conditions**: None (displays message if no tasks)
- **State Change**: None

#### Update Task
- **Action**: `handle_update_task(app: TodoApp)`
- **Input**:
  - task_id (int): Valid task ID in app.tasks
  - title (str, optional): New title if provided (non-empty, trimmed)
  - description (str, optional): New description if provided (trimmed)
  - completed (bool, optional): New completion status if provided
- **Output**: Success/failure confirmation message
- **Error Conditions**: Invalid task_id returns False, empty title raises ValueError
- **State Change**: Updates specified fields of existing task

#### Delete Task
- **Action**: `handle_delete_task(app: TodoApp)`
- **Input**: task_id (int): Valid task ID in app.tasks
- **Output**: Success/failure confirmation message
- **Error Conditions**: Invalid task_id returns False
- **State Change**: Removes task from app.tasks

#### Mark Complete
- **Action**: `handle_mark_complete(app: TodoApp)`
- **Input**: task_id (int): Valid task ID in app.tasks
- **Output**: Success/failure confirmation message
- **Error Conditions**: Invalid task_id returns False
- **State Change**: Sets task.completed to True

#### Mark Incomplete
- **Action**: `handle_mark_incomplete(app: TodoApp)`
- **Input**: task_id (int): Valid task ID in app.tasks
- **Output**: Success/failure confirmation message
- **Error Conditions**: Invalid task_id returns False
- **State Change**: Sets task.completed to False

### Data Models

#### Task Object
```python
{
    "id": int,           # Unique identifier, positive integer
    "title": str,        # Required title, non-empty after trimming
    "description": str,  # Optional description, can be empty string
    "completed": bool    # Boolean completion status
}
```

#### TodoApp Service
```python
{
    "tasks": Dict[int, Task],  # Collection of all tasks
    "next_id": int             # Next ID to assign to new tasks
}
```

### Error Responses
- **Invalid Input**: "Invalid input. Please enter a valid [type]."
- **Non-existent Task**: "No task found with ID [id]"
- **Empty Title**: "Task title cannot be empty!"
- **Invalid Choice**: "Invalid choice. Please enter a number between 1 and 9."

### Business Logic Contracts
- Task IDs are sequential starting from 1
- Titles must not be empty after trimming whitespace
- Descriptions are optional
- Completion status defaults to False for new tasks
- All string inputs are trimmed of leading/trailing whitespace
- Operations are atomic and won't leave inconsistent state