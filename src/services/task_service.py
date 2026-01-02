"""Task service layer for business logic.

Provides a clean separation between CLI and business logic,
enabling testable, independent functions as required by the constitution.
"""

from typing import Optional

from src.lib.validators import (
    validate_category,
    validate_description,
    validate_priority,
    validate_task_id,
    validate_title,
)
from src.models.task import Task, TaskRepository


class TaskService:
    """Service layer for task management operations.

    All methods are independent and testable, with clear inputs/outputs
    and no hidden side effects.
    """

    def __init__(self, repository: Optional[TaskRepository] = None) -> None:
        """Initialize the task service.

        Args:
            repository: Optional TaskRepository instance (creates new if None).
        """
        self._repository = repository or TaskRepository()

    @property
    def repository(self) -> TaskRepository:
        """Get the repository instance."""
        return self._repository

    def add_task(
        self,
        title: str,
        description: Optional[str] = None,
        priority: Optional[str] = None,
        category: Optional[str] = None,
    ) -> Task:
        """Create a new task.

        Args:
            title: Task title (required).
            description: Task description (optional).
            priority: Task priority - high, medium, or low (optional).
            category: Task category for grouping (optional).

        Returns:
            The created Task with assigned ID.

        Raises:
            ValueError: If validation fails.
        """
        # Validate inputs
        validated_title = validate_title(title)
        validated_description = validate_description(description)
        validated_priority = validate_priority(priority)
        validated_category = validate_category(category)

        # Create task
        task = Task(
            title=validated_title,
            description=validated_description,
            priority=validated_priority,
            category=validated_category,
        )

        # Add to repository
        return self._repository.add(task)

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks.

        Returns:
            List of all tasks.
        """
        return self._repository.get_all()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by ID.

        Args:
            task_id: The task ID.

        Returns:
            The Task if found, None otherwise.
        """
        return self._repository.get_by_id(task_id)

    def toggle_complete(self, task_id: int) -> Optional[Task]:
        """Toggle task completion status.

        Args:
            task_id: The task ID.

        Returns:
            The updated Task if found, None otherwise.
        """
        task = self._repository.get_by_id(task_id)
        if task:
            task.completed = not task.completed
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task.

        Args:
            task_id: The task ID.

        Returns:
            True if deleted, False if not found.
        """
        return self._repository.delete(task_id)

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[str] = None,
        category: Optional[str] = None,
    ) -> Optional[Task]:
        """Update task details.

        Args:
            task_id: The task ID.
            title: New title (optional).
            description: New description (optional).
            priority: New priority (optional).
            category: New category (optional).

        Returns:
            The updated Task if found, None otherwise.

        Raises:
            ValueError: If validation fails.
        """
        # Validate inputs (only non-None values)
        updates = {}
        if title is not None:
            updates["title"] = validate_title(title)
        if description is not None:
            updates["description"] = validate_description(description)
        if priority is not None:
            updates["priority"] = validate_priority(priority)
        if category is not None:
            updates["category"] = validate_category(category)

        return self._repository.update(task_id, **updates)

    def search_tasks(self, keyword: str) -> list[Task]:
        """Search tasks by keyword.

        Args:
            keyword: Search term (matches title or description).

        Returns:
            List of matching tasks.
        """
        return self._repository.search(keyword)

    def filter_tasks(
        self,
        status: Optional[bool] = None,
        priority: Optional[str] = None,
        category: Optional[str] = None,
    ) -> list[Task]:
        """Filter tasks by criteria.

        Args:
            status: Filter by completion status (True=completed, False=pending, None=both).
            priority: Filter by priority level.
            category: Filter by category.

        Returns:
            List of matching tasks.
        """
        tasks = self._repository.get_all()

        if status is not None:
            tasks = [t for t in tasks if t.completed == status]
        if priority is not None:
            tasks = [t for t in tasks if t.priority == priority]
        if category is not None:
            tasks = [t for t in tasks if t.category == category]

        return tasks

    def sort_tasks(
        self,
        tasks: Optional[list[Task]] = None,
        by: str = "date",
    ) -> list[Task]:
        """Sort tasks.

        Args:
            tasks: List of tasks to sort (defaults to all tasks).
            by: Sort method - "priority", "date", or "title".

        Returns:
            Sorted list of tasks.
        """
        if tasks is None:
            tasks = self._repository.get_all()

        if by == "priority":
            return self._repository.sort_by_priority(tasks)
        elif by == "date":
            return self._repository.sort_by_due_date(tasks)
        elif by == "title":
            return self._repository.sort_by_title(tasks)
        else:
            return tasks
