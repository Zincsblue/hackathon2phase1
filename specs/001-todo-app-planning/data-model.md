# Data Model: Todo App

## Task Entity

### Fields
- **id** (int): Unique identifier for the task, automatically generated as sequential integer
- **title** (str): Title of the task, required field with validation
- **description** (str): Optional detailed description of the task, can be empty
- **completed** (bool): Status indicator, default is False (incomplete)

### Relationships
- The Task entity is managed by the TodoApp class which maintains a collection of tasks
- Tasks are stored in a dictionary keyed by the unique ID for O(1) lookup performance

### Validation Rules
- ID: Automatically generated, unique within the application session
- Title: Required field, cannot be empty or whitespace-only (validated on creation/update)
- Description: Optional, trimmed of leading/trailing whitespace
- Completed: Boolean value only, represents completion status

### State Transitions
- Creation: `completed = False` (default)
- Update: `completed` can transition between `True` and `False` states
- Deletion: Task is removed from the collection entirely

## TodoApp Entity

### Fields
- **tasks** (Dict[int, Task]): In-memory storage of all tasks, keyed by ID
- **next_id** (int): Counter for generating unique task IDs, starts at 1

### Relationships
- Contains and manages multiple Task entities
- Provides CRUD operations for Task entities
- Maintains the in-memory state of the entire todo list

### Validation Rules
- Prevents access to non-existent task IDs
- Validates all inputs before performing operations
- Ensures atomic operations to maintain data integrity