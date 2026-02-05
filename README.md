# Todo App - Phase I: In-Memory Python Console Application

## Overview
This is a minimal CLI todo app built using in-memory storage only, developed as part of the hackathon phase I requirements.

## Features
- Add task
- Delete task
- Update task
- View tasks
- Mark complete / incomplete

## Data Model
Each task has:
- ID (integer)
- Title (string)
- Description (string, optional)
- Completed status (boolean)

## Architecture
- **Separation of Concerns**: Business logic is separated from CLI interface
- **In-Memory Storage**: All data is stored in memory only (no persistence)
- **Standard Library Only**: Uses only Python standard library modules
- **Input Validation**: Handles invalid input appropriately

## Files
- `todo_app.py`: Main application with TodoApp class and CLI interface
- `test_todo_app.py`: Comprehensive tests for all functionality
- `demo_todo_app.py`: Demonstration script showing all features

## Running the Application
```bash
python todo_app.py
```

## Running Tests
```bash
python test_todo_app.py
```

## Running Demo
```bash
python demo_todo_app.py
```

## Design Decisions
1. **Object-Oriented Design**: Used classes to encapsulate functionality
2. **Type Hints**: Added for better code clarity and IDE support
3. **Error Handling**: Proper validation and error messages
4. **Clean Interface**: Well-defined public methods with clear responsibilities
5. **Memory Efficiency**: Efficient data structures for in-memory storage

## Constraints Implemented
- ✅ In-memory data storage only
- ✅ Single user support
- ✅ No database, file, web, or AI dependencies
- ✅ Separated business logic from CLI interface
- ✅ Input validation and error handling
- ✅ Standard library only