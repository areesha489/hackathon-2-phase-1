# Data Model: Task Management Console App

**Feature**: 1-task-app
**Date**: 2026-01-01

## Task Entity

### Attributes

| Field | Type | Required | Default | Validation | Description |
|-------|------|----------|---------|------------|-------------|
| `id` | int | Yes | Auto-generated | Must be positive, unique | Unique identifier |
| `title` | str | Yes | N/A | 1-200 chars, non-empty | Short task description |
| `description` | str | No | None | 0-2000 chars | Detailed task information |
| `priority` | str | No | None | Must be: high, medium, or low | Importance level |
| `category` | str | No | None | 0-50 chars | Tag for grouping |
| `completed` | bool | No | False | N/A | Completion status |
| `created_at` | datetime | Yes | Auto-generated | N/A | Creation timestamp |
| `due_date` | datetime | No | None | N/A | Optional deadline |

### Data Types

```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """Represents a single task in the system."""
    title: str
    description: Optional[str] = None
    priority: Optional[str] = None  # "high", "medium", or "low"
    category: Optional[str] = None
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    due_date: Optional[datetime] = None
    id: int = 0  # Set by repository
```

### Validation Rules

#### Priority Values

Valid priority values:
- `"high"` - High priority, urgent items
- `"medium"` - Medium priority, normal importance
- `"low"` - Low priority, can wait
- `None` - No priority assigned

Priority ordering (high to low):
```
high > medium > low > None
```

#### Category Rules

- Maximum 50 characters
- Case-sensitive (preserved as entered)
- Empty string treated as None
- Used for grouping and filtering

#### Title Rules

- Required field
- Minimum 1 character
- Maximum 200 characters
- Leading/trailing whitespace stripped

#### Description Rules

- Optional field
- Maximum 2000 characters
- Can be empty string (stored as None)

## Repository (In-Memory Storage)

### TaskRepository Class

```python
class TaskRepository:
    """In-memory storage for tasks."""

    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        """Add a new task with generated ID."""
        task.id = self._next_id
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve task by ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all(self) -> list[Task]:
        """Return all tasks."""
        return self._tasks.copy()

    def update(self, task_id: int, **kwargs) -> Optional[Task]:
        """Update task fields. Returns updated task or None."""
        task = self.get_by_id(task_id)
        if task:
            for key, value in kwargs.items():
                if value is not None:
                    setattr(task, key, value)
        return task

    def delete(self, task_id: int) -> bool:
        """Delete task by ID. Returns True if deleted."""
        task = self.get_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def search(self, keyword: str) -> list[Task]:
        """Search by keyword in title or description."""
        keyword_lower = keyword.lower()
        return [t for t in self._tasks
                if keyword_lower in t.title.lower()
                or keyword_lower in (t.description or "").lower()]

    def filter_by_status(self, completed: bool) -> list[Task]:
        """Filter by completion status."""
        return [t for t in self._tasks if t.completed == completed]

    def filter_by_priority(self, priority: str) -> list[Task]:
        """Filter by priority level."""
        return [t for t in self._tasks if t.priority == priority]

    def filter_by_category(self, category: str) -> list[Task]:
        """Filter by category."""
        return [t for t in self._tasks if t.category == category]

    def sort_by_priority(self, tasks: list[Task]) -> list[Task]:
        """Sort by priority (high > medium > low > None)."""
        priority_order = {"high": 0, "medium": 1, "low": 2, None: 3}
        return sorted(tasks, key=lambda t: priority_order.get(t.priority, 3))

    def sort_by_due_date(self, tasks: list[Task]) -> list[Task]:
        """Sort by due date (earlier first, None last)."""
        return sorted(tasks, key=lambda t: (t.due_date is None, t.due_date or ""))

    def sort_by_title(self, tasks: list[Task]) -> list[Task]:
        """Sort alphabetically by title."""
        return sorted(tasks, key=lambda t: t.title.lower())
```

### State Transitions

```
Task Creation:
  (no task) → Task with id, pending status

Mark Complete:
  pending → completed

Mark Incomplete:
  completed → pending

Delete:
  any state → (removed from repository)
```

### Error Conditions

| Condition | Error Message | Exit Code |
|-----------|---------------|-----------|
| Task ID not found | "Task with ID {id} not found" | 1 |
| Empty title | "Task title cannot be empty" | 1 |
| Invalid priority | "Priority must be high, medium, or low" | 1 |
| Invalid ID format | "Task ID must be a positive integer" | 2 |
