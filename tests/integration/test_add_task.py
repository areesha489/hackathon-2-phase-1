"""Integration tests for add task workflow."""

import subprocess
import sys
from io import StringIO

import pytest

from src.cli.commands import TaskCLI
from src.services.task_service import TaskService


class TestAddTaskIntegration:
    """Integration tests for adding tasks."""

    def test_add_task_basic(self):
        """Test adding a basic task with title only."""
        service = TaskService()
        task = service.add_task("Buy groceries")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description is None
        assert task.priority is None
        assert task.category is None
        assert task.completed is False

    def test_add_task_with_all_fields(self):
        """Test adding a task with all fields."""
        service = TaskService()
        task = service.add_task(
            title="Finish report",
            description="Complete Q4 analysis",
            priority="high",
            category="work",
        )

        assert task.id == 1
        assert task.title == "Finish report"
        assert task.description == "Complete Q4 analysis"
        assert task.priority == "high"
        assert task.category == "work"
        assert task.completed is False

    def test_add_task_auto_increment_ids(self):
        """Test that task IDs auto-increment."""
        service = TaskService()

        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_empty_title_fails(self):
        """Test that empty title raises error."""
        service = TaskService()

        with pytest.raises(ValueError, match="cannot be empty"):
            service.add_task("")

    def test_add_task_whitespace_title_fails(self):
        """Test that whitespace-only title raises error."""
        service = TaskService()

        with pytest.raises(ValueError, match="cannot be empty"):
            service.add_task("   ")

    def test_add_task_invalid_priority_fails(self):
        """Test that invalid priority raises error."""
        service = TaskService()

        with pytest.raises(ValueError, match="Priority must be"):
            service.add_task("Task", priority="urgent")

    def test_add_cli_basic(self):
        """Test CLI add command with basic input."""
        cli = TaskService()
        # Simulate CLI call
        task = cli.add_task("Test task")

        assert task.title == "Test task"
        assert cli.get_all_tasks()[0].title == "Test task"

    def test_add_cli_with_options(self):
        """Test CLI add command with all options."""
        service = TaskService()
        task = service.add_task(
            title="Important work",
            description="Do the thing",
            priority="medium",
            category="work",
        )

        assert task.title == "Important work"
        assert task.description == "Do the thing"
        assert task.priority == "medium"
        assert task.category == "work"


class TestAddTaskCLI:
    """End-to-end CLI tests for add command."""

    def test_cli_add_outputs_created_message(self, capsys):
        """Test that add command outputs success message."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])

        captured = capsys.readouterr()
        assert "Task created" in captured.out
        assert "ID 1" in captured.out
        assert "Test task" in captured.out

    def test_cli_add_with_priority(self, capsys):
        """Test add command with priority option."""
        cli = TaskCLI()
        result = cli.run(["add", "High priority task", "-p", "high"])

        captured = capsys.readouterr()
        assert result == 0
        assert "high" in captured.out

    def test_cli_add_with_category(self, capsys):
        """Test add command with category option."""
        cli = TaskCLI()
        result = cli.run(["add", "Categorized task", "-c", "home"])

        captured = capsys.readouterr()
        assert result == 0
        assert "home" in captured.out
