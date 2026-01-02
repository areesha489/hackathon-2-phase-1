# Quickstart: Task Management Console App

**Feature**: 1-task-app
**Date**: 2026-01-01

## Installation

```bash
# Clone the repository
git clone <repo-url>
cd todo_hackathon

# No additional installation needed - pure Python stdlib
# Just ensure Python 3.11+ is installed
python --version  # Should show 3.11 or higher
```

## Usage

### Adding Tasks

```bash
# Basic task
python todo.py add "Buy groceries"

# Task with description and priority
python todo.py add "Finish report" -d "Complete Q4 analysis" -p high

# Task with category
python todo.py add "Call mom" -c personal -p medium
```

### Viewing Tasks

```bash
# List all tasks
python todo.py list

# Filter by status
python todo.py list --status pending
python todo.py list --status completed

# Filter by priority
python todo.py list --priority high

# Filter by category
python todo.py list --category work

# Sort results
python todo.py list --sort priority    # High to low
python todo.py list --sort date        # By creation date
python todo.py list --sort title       # Alphabetically
```

### Viewing Task Details

```bash
# View specific task
python todo.py view 1
```

### Managing Task Status

```bash
# Mark task as complete
python todo.py complete 1

# Toggle back to pending
python todo.py complete 1
```

### Updating Tasks

```bash
# Update title
python todo.py update 1 --title "New title"

# Update priority
python todo.py update 1 -p low

# Update multiple fields
python todo.py update 1 --title "Updated" -d "New description" -c work
```

### Deleting Tasks

```bash
# Delete with confirmation
python todo.py delete 1

# Skip confirmation
python todo.py delete 1 --confirm
```

### Searching

```bash
# Search by keyword
python todo.py search "groceries"
```

### Getting Help

```bash
# Show all commands
python todo.py help

# Show command-specific help
python todo.py help add
python todo.py help list
```

## Example Workflow

```bash
# Start fresh
$ python todo.py list
No tasks found.

# Add some tasks
$ python todo.py add "Buy groceries" -p high -c personal
Task created: ID 1 - Buy groceries

$ python todo.py add "Finish report" -p high -c work
Task created: ID 2 - Finish report

$ python todo.py add "Call mom" -p medium -c personal
Task created: ID 3 - Call mom

# View all
$ python todo.py list
ID  Title          Category  Priority  Status
1   Buy groceries  personal  high      pending
2   Finish report  work      high      pending
3   Call mom       personal  medium    pending

# Complete a task
$ python todo.py complete 1
Task 1 marked as completed

# Filter to see pending work tasks
$ python todo.py list --status pending --category work
ID  Title         Category  Priority  Status
2   Finish report work      high      pending

# Search
$ python todo.py search "report"
ID  Title         Category  Priority  Status
2   Finish report work      high      pending
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Error (task not found, validation failed) |
| 2 | Usage error (missing required arguments) |

## Data Storage

Data is stored **in-memory only**. When the application exits, all tasks are lost. For Phase I, there is no persistence layer.

## File Structure

```
todo_hackathon/
├── todo.py              # Entry point
├── src/
│   ├── models/
│   │   └── task.py      # Task dataclass
│   ├── services/
│   │   └── task_service.py  # Business logic
│   ├── cli/
│   │   └── commands.py  # CLI handlers
│   └── lib/
│       ├── validators.py
│       └── formatters.py
└── tests/
    ├── unit/
    ├── integration/
    └── contract/
```
