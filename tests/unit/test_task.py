"""Unit tests for Task model."""

import pytest
from datetime import datetime

from src.models.task import Task, TaskRepository


class TestTaskModel:
    """Unit tests for Task dataclass."""

    def test_create_task_with_required_fields(self):
        """Test creating a task with only required fields."""
        task = Task(title="Test task")

        assert task.title == "Test task"
        assert task.description is None
        assert task.priority is None
        assert task.category is None
        assert task.completed is False
        assert task.id == 0
        assert isinstance(task.created_at, datetime)

    def test_create_task_with_all_fields(self):
        """Test creating a task with all fields."""
        task = Task(
            title="Test task",
            description="Description",
            priority="high",
            category="work",
            completed=True,
        )

        assert task.title == "Test task"
        assert task.description == "Description"
        assert task.priority == "high"
        assert task.category == "work"
        assert task.completed is True

    def test_task_equality(self):
        """Test task equality by ID."""
        task1 = Task(id=1, title="Task 1")
        task2 = Task(id=1, title="Task 1")
        task3 = Task(id=2, title="Task 3")

        assert task1 == task2
        assert task1 != task3

    def test_task_immutable_after_creation(self):
        """Test that task fields can be modified."""
        task = Task(title="Original")
        task.title = "Modified"
        task.completed = True

        assert task.title == "Modified"
        assert task.completed is True


class TestTaskValidation:
    """Unit tests for Task validation."""

    def test_empty_title_raises_error(self):
        """Test that empty title raises ValueError."""
        with pytest.raises(ValueError, match="cannot be empty"):
            Task(title="")

    def test_whitespace_title_raises_error(self):
        """Test that whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="cannot be empty"):
            Task(title="   ")

    def test_title_too_long_raises_error(self):
        """Test that title over 200 chars raises ValueError."""
        with pytest.raises(ValueError, match="200 characters or less"):
            Task(title="x" * 201)

    def test_description_too_long_raises_error(self):
        """Test that description over 2000 chars raises ValueError."""
        with pytest.raises(ValueError, match="2000 characters or less"):
            Task(title="Valid title", description="x" * 2001)

    def test_category_too_long_raises_error(self):
        """Test that category over 50 chars raises ValueError."""
        with pytest.raises(ValueError, match="50 characters or less"):
            Task(title="Valid title", category="x" * 51)

    def test_invalid_priority_raises_error(self):
        """Test that invalid priority raises ValueError."""
        with pytest.raises(ValueError, match="Priority must be"):
            Task(title="Valid title", priority="urgent")


class TestTaskRepository:
    """Unit tests for TaskRepository."""

    def test_add_task(self):
        """Test adding a task to repository."""
        repo = TaskRepository()
        task = repo.add(Task(title="Test"))

        assert task.id == 1
        assert repo.count == 1

    def test_get_by_id(self):
        """Test getting task by ID."""
        repo = TaskRepository()
        added = repo.add(Task(title="Test"))
        retrieved = repo.get_by_id(added.id)

        assert retrieved is added

    def test_get_by_id_not_found(self):
        """Test getting non-existent task returns None."""
        repo = TaskRepository()
        result = repo.get_by_id(999)

        assert result is None

    def test_get_all(self):
        """Test getting all tasks."""
        repo = TaskRepository()
        repo.add(Task(title="Task 1"))
        repo.add(Task(title="Task 2"))

        all_tasks = repo.get_all()

        assert len(all_tasks) == 2

    def test_get_all_returns_copy(self):
        """Test that get_all returns a copy."""
        repo = TaskRepository()
        repo.add(Task(title="Task"))
        all_tasks = repo.get_all()
        all_tasks.append(None)  # Modify copy

        assert repo.count == 1

    def test_delete_task(self):
        """Test deleting a task."""
        repo = TaskRepository()
        task = repo.add(Task(title="Test"))
        repo.add(Task(title="Task 2"))

        result = repo.delete(task.id)

        assert result is True
        assert repo.count == 1

    def test_delete_task_not_found(self):
        """Test deleting non-existent task."""
        repo = TaskRepository()
        result = repo.delete(999)

        assert result is False

    def test_update_task(self):
        """Test updating a task."""
        repo = TaskRepository()
        task = repo.add(Task(title="Original"))
        updated = repo.update(task.id, title="Updated")

        assert updated is not None
        assert updated.title == "Updated"

    def test_update_task_not_found(self):
        """Test updating non-existent task."""
        repo = TaskRepository()
        result = repo.update(999, title="Updated")

        assert result is None

    def test_search_tasks(self):
        """Test searching tasks."""
        repo = TaskRepository()
        repo.add(Task(title="Buy groceries"))
        repo.add(Task(title="Cook dinner"))
        repo.add(Task(title="Clean house"))

        results = repo.search("buy")

        assert len(results) == 1
        assert results[0].title == "Buy groceries"

    def test_search_case_insensitive(self):
        """Test search is case insensitive."""
        repo = TaskRepository()
        repo.add(Task(title="BUY"))
        repo.add(Task(title="buy"))

        results = repo.search("buy")

        assert len(results) == 2

    def test_filter_by_status(self):
        """Test filtering by completion status."""
        repo = TaskRepository()
        pending = repo.add(Task(title="Pending"))
        repo.add(Task(title="Completed", completed=True))

        pending_results = repo.filter_by_status(False)
        completed_results = repo.filter_by_status(True)

        assert len(pending_results) == 1
        assert len(completed_results) == 1
        assert pending_results[0].id == pending.id

    def test_filter_by_priority(self):
        """Test filtering by priority."""
        repo = TaskRepository()
        repo.add(Task(title="High", priority="high"))
        repo.add(Task(title="Low", priority="low"))

        high_results = repo.filter_by_priority("high")

        assert len(high_results) == 1
        assert high_results[0].title == "High"

    def test_filter_by_category(self):
        """Test filtering by category."""
        repo = TaskRepository()
        repo.add(Task(title="Work", category="work"))
        repo.add(Task(title="Home", category="home"))

        work_results = repo.filter_by_category("work")

        assert len(work_results) == 1
        assert work_results[0].title == "Work"

    def test_sort_by_priority(self):
        """Test sorting by priority."""
        repo = TaskRepository()
        repo.add(Task(title="Low", priority="low"))
        repo.add(Task(title="High", priority="high"))
        repo.add(Task(title="Medium", priority="medium"))
        repo.add(Task(title="None"))

        sorted_tasks = repo.sort_by_priority(repo.get_all())

        assert sorted_tasks[0].priority == "high"
        assert sorted_tasks[1].priority == "medium"
        assert sorted_tasks[2].priority == "low"
        assert sorted_tasks[3].priority is None

    def test_sort_by_title(self):
        """Test sorting by title."""
        repo = TaskRepository()
        repo.add(Task(title="Zebra"))
        repo.add(Task(title="Apple"))
        repo.add(Task(title="Banana"))

        sorted_tasks = repo.sort_by_title(repo.get_all())

        assert sorted_tasks[0].title == "Apple"
        assert sorted_tasks[1].title == "Banana"
        assert sorted_tasks[2].title == "Zebra"

    def test_repository_count(self):
        """Test repository count property."""
        repo = TaskRepository()
        assert repo.count == 0

        repo.add(Task(title="Task 1"))
        assert repo.count == 1

        repo.add(Task(title="Task 2"))
        assert repo.count == 2
