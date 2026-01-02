"""Integration tests for priority and category features."""

import pytest

from src.cli.commands import TaskCLI
from src.services.task_service import TaskService


class TestPrioritiesCategoriesIntegration:
    """Integration tests for priorities and categories."""

    def test_add_task_with_priority(self):
        """Test adding task with different priorities."""
        service = TaskService()

        high = service.add_task("High task", priority="high")
        medium = service.add_task("Medium task", priority="medium")
        low = service.add_task("Low task", priority="low")

        assert high.priority == "high"
        assert medium.priority == "medium"
        assert low.priority == "low"

    def test_add_task_with_category(self):
        """Test adding task with different categories."""
        service = TaskService()

        work = service.add_task("Work task", category="work")
        home = service.add_task("Home task", category="home")

        assert work.category == "work"
        assert home.category == "home"

    def test_add_task_with_both(self):
        """Test adding task with priority and category."""
        service = TaskService()
        task = service.add_task(
            "Task",
            priority="high",
            category="important",
        )

        assert task.priority == "high"
        assert task.category == "important"

    def test_update_priority(self):
        """Test updating task priority."""
        service = TaskService()
        task = service.add_task("Task")

        updated = service.update_task(task.id, priority="high")
        assert updated.priority == "high"

        # Update again
        updated = service.update_task(task.id, priority="low")
        assert updated.priority == "low"

    def test_update_category(self):
        """Test updating task category."""
        service = TaskService()
        task = service.add_task("Task")

        updated = service.update_task(task.id, category="work")
        assert updated.category == "work"

    def test_filter_by_priority(self):
        """Test filtering tasks by priority."""
        service = TaskService()
        service.add_task("High 1", priority="high")
        service.add_task("High 2", priority="high")
        service.add_task("Low 1", priority="low")

        high_tasks = service.filter_tasks(priority="high")
        assert len(high_tasks) == 2

    def test_filter_by_category(self):
        """Test filtering tasks by category."""
        service = TaskService()
        service.add_task("Work 1", category="work")
        service.add_task("Work 2", category="work")
        service.add_task("Home 1", category="home")

        work_tasks = service.filter_tasks(category="work")
        assert len(work_tasks) == 2


class TestPrioritiesCategoriesCLI:
    """CLI tests for priority and category features."""

    def test_cli_add_with_priority(self, capsys):
        """Test adding task with priority via CLI."""
        cli = TaskCLI()
        result = cli.run(["add", "Task", "-p", "high"])

        assert result == 0
        captured = capsys.readouterr()
        assert "high" in captured.out

    def test_cli_add_with_category(self, capsys):
        """Test adding task with category via CLI."""
        cli = TaskCLI()
        result = cli.run(["add", "Task", "-c", "work"])

        assert result == 0
        captured = capsys.readouterr()
        assert "work" in captured.out

    def test_cli_update_priority(self, capsys):
        """Test updating priority via CLI."""
        cli = TaskCLI()
        cli.run(["add", "Task"])
        result = cli.run(["update", "1", "-p", "high"])

        assert result == 0
        captured = capsys.readouterr()
        assert "high" in captured.out

    def test_cli_list_filter_by_priority(self, capsys):
        """Test list command filters by priority."""
        cli = TaskCLI()
        cli.run(["add", "High task", "-p", "high"])
        cli.run(["add", "Low task", "-p", "low"])

        result = cli.run(["list", "--priority", "high"])

        assert result == 0
        captured = capsys.readouterr()
        assert "High task" in captured.out
        assert "Low task" not in captured.out

    def test_cli_list_filter_by_category(self, capsys):
        """Test list command filters by category."""
        cli = TaskCLI()
        cli.run(["add", "Work task", "-c", "work"])
        cli.run(["add", "Home task", "-c", "home"])

        result = cli.run(["list", "--category", "work"])

        assert result == 0
        captured = capsys.readouterr()
        assert "Work task" in captured.out
        assert "Home task" not in captured.out

    def test_cli_add_invalid_priority(self, capsys):
        """Test adding task with invalid priority."""
        cli = TaskCLI()
        result = cli.run(["add", "Task", "-p", "urgent"])

        assert result == 1
        captured = capsys.readouterr()
        assert "Priority must be" in captured.err
