"""Task model and repository for the Task Management Console App."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a single task in the system.

    Attributes:
        id: Unique positive integer identifier, auto-generated when added.
        title: Short description of the task (required, 1-200 characters).
        description: Detailed information about the task (optional).
        priority: Importance level - high, medium, or low (optional).
        category: Label for grouping tasks (optional, max 50 chars).
        completed: Boolean indicating if task is done.
        created_at: Timestamp when task was created.
        due_date: Optional deadline for the task.
    """

    title: str
    description: Optional[str] = None
    priority: Optional[str] = None  # "high", "medium", or "low"
    category: Optional[str] = None
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    due_date: Optional[datetime] = None
    id: int = 0  # Set by repository

    def __post_init__(self) -> None:
        """Validate task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")

        if len(self.title) > 200:
            raise ValueError("Task title must be 200 characters or less")

        if self.description is not None and len(self.description) > 2000:
            raise ValueError("Task description must be 2000 characters or less")

        if self.category is not None and len(self.category) > 50:
            raise ValueError("Task category must be 50 characters or less")

        if self.priority is not None and self.priority not in ("high", "medium", "low"):
            raise ValueError("Priority must be 'high', 'medium', or 'low'")


class TaskRepository:
    """In-memory storage for tasks.

    Provides CRUD operations and search/filter/sort capabilities
    for the Task Management Console App.
    """

    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        """Add a new task with a generated unique ID.

        Args:
            task: The Task object to add (ID will be set).

        Returns:
            The added Task with assigned ID.
        """
        task.id = self._next_id
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all(self) -> list[Task]:
        """Return a copy of all tasks.

        Returns:
            List of all tasks in the repository.
        """
        return self._tasks.copy()

    def update(self, task_id: int, **kwargs) -> Optional[Task]:
        """Update task fields.

        Args:
            task_id: The ID of the task to update.
            **kwargs: Field names and new values to set.

        Returns:
            The updated Task if found, None otherwise.
        """
        task = self.get_by_id(task_id)
        if task:
            for key, value in kwargs.items():
                if value is not None:
                    setattr(task, key, value)
        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if deleted, False if not found.
        """
        task = self.get_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def search(self, keyword: str) -> list[Task]:
        """Search tasks by keyword in title or description.

        Case-insensitive substring match.

        Args:
            keyword: The search term.

        Returns:
            List of matching tasks.
        """
        keyword_lower = keyword.lower()
        return [
            t
            for t in self._tasks
            if keyword_lower in t.title.lower()
            or keyword_lower in (t.description or "").lower()
        ]

    def filter_by_status(self, completed: bool) -> list[Task]:
        """Filter tasks by completion status.

        Args:
            completed: True for completed, False for pending.

        Returns:
            List of tasks matching the status.
        """
        return [t for t in self._tasks if t.completed == completed]

    def filter_by_priority(self, priority: str) -> list[Task]:
        """Filter tasks by priority level.

        Args:
            priority: The priority level to filter by.

        Returns:
            List of tasks with the matching priority.
        """
        return [t for t in self._tasks if t.priority == priority]

    def filter_by_category(self, category: str) -> list[Task]:
        """Filter tasks by category.

        Args:
            category: The category to filter by.

        Returns:
            List of tasks with the matching category.
        """
        return [t for t in self._tasks if t.category == category]

    def sort_by_priority(self, tasks: list[Task]) -> list[Task]:
        """Sort tasks by priority (high > medium > low > None).

        Args:
            tasks: List of tasks to sort.

        Returns:
            Sorted list of tasks.
        """
        priority_order = {"high": 0, "medium": 1, "low": 2, None: 3}
        return sorted(tasks, key=lambda t: priority_order.get(t.priority, 3))

    def sort_by_due_date(self, tasks: list[Task]) -> list[Task]:
        """Sort tasks by due date (earlier first, None last).

        Args:
            tasks: List of tasks to sort.

        Returns:
            Sorted list of tasks.
        """
        return sorted(tasks, key=lambda t: (t.due_date is None, t.due_date or ""))

    def sort_by_title(self, tasks: list[Task]) -> list[Task]:
        """Sort tasks alphabetically by title (case-insensitive).

        Args:
            tasks: List of tasks to sort.

        Returns:
            Sorted list of tasks.
        """
        return sorted(tasks, key=lambda t: t.title.lower())

    @property
    def count(self) -> int:
        """Return the number of tasks in the repository."""
        return len(self._tasks)
