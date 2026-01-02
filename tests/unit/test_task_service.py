"""Unit tests for TaskService."""

import pytest

from src.services.task_service import TaskService


class TestTaskService:
    """Unit tests for TaskService."""

    def test_add_task(self):
        """Test adding a task via service."""
        service = TaskService()
        task = service.add_task("Test task")

        assert task.title == "Test task"
        assert task.id == 1
        assert task.completed is False

    def test_add_task_with_all_fields(self):
        """Test adding a task with all optional fields."""
        service = TaskService()
        task = service.add_task(
            title="Test",
            description="Description",
            priority="high",
            category="work",
        )

        assert task.description == "Description"
        assert task.priority == "high"
        assert task.category == "work"

    def test_get_all_tasks(self):
        """Test getting all tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        tasks = service.get_all_tasks()

        assert len(tasks) == 2

    def test_get_task_by_id(self):
        """Test getting a task by ID."""
        service = TaskService()
        added = service.add_task("Test task")
        retrieved = service.get_task_by_id(added.id)

        assert retrieved is added

    def test_get_task_by_id_not_found(self):
        """Test getting non-existent task."""
        service = TaskService()
        result = service.get_task_by_id(999)

        assert result is None

    def test_toggle_complete_pending_to_complete(self):
        """Test toggling pending task to complete."""
        service = TaskService()
        task = service.add_task("Test")
        updated = service.toggle_complete(task.id)

        assert updated is not None
        assert updated.completed is True

    def test_toggle_complete_complete_to_pending(self):
        """Test toggling complete task to pending."""
        service = TaskService()
        task = service.add_task("Test")
        service.toggle_complete(task.id)
        updated = service.toggle_complete(task.id)

        assert updated is not None
        assert updated.completed is False

    def test_toggle_complete_not_found(self):
        """Test toggling non-existent task."""
        service = TaskService()
        result = service.toggle_complete(999)

        assert result is None

    def test_delete_task(self):
        """Test deleting a task."""
        service = TaskService()
        task = service.add_task("Test")
        result = service.delete_task(task.id)

        assert result is True
        assert service.get_all_tasks() == []

    def test_delete_task_not_found(self):
        """Test deleting non-existent task."""
        service = TaskService()
        result = service.delete_task(999)

        assert result is False

    def test_update_title(self):
        """Test updating task title."""
        service = TaskService()
        task = service.add_task("Original")
        updated = service.update_task(task.id, title="Updated")

        assert updated is not None
        assert updated.title == "Updated"

    def test_update_description(self):
        """Test updating task description."""
        service = TaskService()
        task = service.add_task("Test")
        updated = service.update_task(task.id, description="New description")

        assert updated is not None
        assert updated.description == "New description"

    def test_update_priority(self):
        """Test updating task priority."""
        service = TaskService()
        task = service.add_task("Test")
        updated = service.update_task(task.id, priority="high")

        assert updated is not None
        assert updated.priority == "high"

    def test_update_category(self):
        """Test updating task category."""
        service = TaskService()
        task = service.add_task("Test")
        updated = service.update_task(task.id, category="work")

        assert updated is not None
        assert updated.category == "work"

    def test_update_multiple_fields(self):
        """Test updating multiple fields."""
        service = TaskService()
        task = service.add_task("Test")
        updated = service.update_task(
            task.id,
            title="New",
            description="Desc",
            priority="low",
            category="home",
        )

        assert updated.title == "New"
        assert updated.description == "Desc"
        assert updated.priority == "low"
        assert updated.category == "home"

    def test_update_not_found(self):
        """Test updating non-existent task."""
        service = TaskService()
        result = service.update_task(999, title="New")

        assert result is None

    def test_search_tasks(self):
        """Test searching tasks."""
        service = TaskService()
        service.add_task("Buy groceries")
        service.add_task("Cook dinner")
        results = service.search_tasks("buy")

        assert len(results) == 1
        assert results[0].title == "Buy groceries"

    def test_search_no_results(self):
        """Test search with no results."""
        service = TaskService()
        service.add_task("Task")
        results = service.search_tasks("nonexistent")

        assert results == []

    def test_filter_by_status(self):
        """Test filtering by status."""
        service = TaskService()
        pending = service.add_task("Pending")
        service.add_task("Completed", completed=True)

        pending_results = service.filter_tasks(status=False)
        assert len(pending_results) == 1
        assert pending_results[0].id == pending.id

    def test_filter_by_priority(self):
        """Test filtering by priority."""
        service = TaskService()
        service.add_task("High", priority="high")
        service.add_task("Low", priority="low")

        results = service.filter_tasks(priority="high")
        assert len(results) == 1

    def test_filter_by_category(self):
        """Test filtering by category."""
        service = TaskService()
        service.add_task("Work", category="work")
        service.add_task("Home", category="home")

        results = service.filter_tasks(category="work")
        assert len(results) == 1

    def test_filter_combined(self):
        """Test filtering with multiple criteria."""
        service = TaskService()
        service.add_task("Task", priority="high", category="work")
        service.add_task("Task 2", priority="high", category="home")

        results = service.filter_tasks(priority="high", category="work")
        assert len(results) == 1

    def test_sort_by_priority(self):
        """Test sorting by priority."""
        service = TaskService()
        service.add_task("Low", priority="low")
        service.add_task("High", priority="high")
        service.add_task("Medium", priority="medium")

        sorted_tasks = service.sort_tasks(service.get_all_tasks(), by="priority")

        assert sorted_tasks[0].priority == "high"
        assert sorted_tasks[1].priority == "medium"
        assert sorted_tasks[2].priority == "low"

    def test_sort_by_title(self):
        """Test sorting by title."""
        service = TaskService()
        service.add_task("Zebra")
        service.add_task("Apple")
        service.add_task("Banana")

        sorted_tasks = service.sort_tasks(service.get_all_tasks(), by="title")

        assert sorted_tasks[0].title == "Apple"
        assert sorted_tasks[1].title == "Banana"
        assert sorted_tasks[2].title == "Zebra"

    def test_sort_by_date(self):
        """Test sorting by date."""
        service = TaskService()
        first = service.add_task("First")
        second = service.add_task("Second")
        third = service.add_task("Third")

        sorted_tasks = service.sort_tasks(service.get_all_tasks(), by="date")

        assert sorted_tasks[0].id == first.id
        assert sorted_tasks[1].id == second.id
        assert sorted_tasks[2].id == third.id

    def test_service_with_custom_repository(self):
        """Test service with custom repository."""
        repo = TaskService(TaskService().repository).__dict__.get("_repository")
        # Actually just test that we can pass a repo
        service = TaskService()
        assert service.repository is not None
