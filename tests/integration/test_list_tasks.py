"""Integration tests for list task workflow."""

import pytest

from src.cli.commands import TaskCLI
from src.services.task_service import TaskService


class TestListTasksIntegration:
    """Integration tests for listing tasks."""

    def test_list_empty(self):
        """Test listing with no tasks."""
        service = TaskService()
        tasks = service.get_all_tasks()

        assert tasks == []

    def test_list_all_tasks(self):
        """Test listing all tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        tasks = service.get_all_tasks()
        assert len(tasks) == 3

    def test_list_shows_task_details(self):
        """Test that list includes task details."""
        service = TaskService()
        service.add_task("Test task", priority="high", category="work")

        tasks = service.get_all_tasks()
        task = tasks[0]

        assert task.title == "Test task"
        assert task.priority == "high"
        assert task.category == "work"


class TestListCLI:
    """CLI tests for list command."""

    def test_cli_list_empty(self, capsys):
        """Test list command with no tasks."""
        cli = TaskCLI()
        cli.run(["list"])

        captured = capsys.readouterr()
        assert "No tasks found" in captured.out

    def test_cli_list_shows_tasks(self, capsys):
        """Test list command shows tasks."""
        service = TaskCLI()
        service.run(["add", "Task 1"])
        service.run(["add", "Task 2"])

        cli = TaskCLI()
        cli.run(["list"])

        captured = capsys.readouterr()
        assert "Task 1" in captured.out
        assert "Task 2" in captured.out

    def test_cli_list_filter_by_status_pending(self, capsys):
        """Test list command filters by pending status."""
        cli = TaskCLI()
        cli.run(["add", "Task 1"])
        cli.run(["add", "Task 2"])
        cli.run(["complete", "1"])

        cli.run(["list", "--status", "pending"])

        captured = capsys.readouterr()
        assert "Task 1" not in captured.out
        assert "Task 2" in captured.out

    def test_cli_list_filter_by_priority(self, capsys):
        """Test list command filters by priority."""
        cli = TaskCLI()
        cli.run(["add", "High task", "-p", "high"])
        cli.run(["add", "Low task", "-p", "low"])

        cli.run(["list", "--priority", "high"])

        captured = capsys.readouterr()
        assert "High task" in captured.out
        assert "Low task" not in captured.out

    def test_cli_list_sort_by_priority(self, capsys):
        """Test list command sorts by priority."""
        cli = TaskCLI()
        cli.run(["add", "Low task", "-p", "low"])
        cli.run(["add", "High task", "-p", "high"])
        cli.run(["add", "Medium task", "-p", "medium"])

        cli.run(["list", "--sort", "priority"])

        captured = capsys.readouterr()
        output = captured.out
        # High should appear before medium and low
        high_pos = output.find("High task")
        medium_pos = output.find("Medium task")
        low_pos = output.find("Low task")
        assert high_pos < medium_pos < low_pos
