"""Integration tests for update task workflow."""

import pytest

from src.cli.commands import TaskCLI
from src.services.task_service import TaskService


class TestUpdateTaskIntegration:
    """Integration tests for updating tasks."""

    def test_update_title(self):
        """Test updating task title."""
        service = TaskService()
        task = service.add_task("Original title")

        updated = service.update_task(task.id, title="New title")

        assert updated is not None
        assert updated.title == "New title"

    def test_update_description(self):
        """Test updating task description."""
        service = TaskService()
        task = service.add_task("Test task")

        updated = service.update_task(task.id, description="New description")

        assert updated is not None
        assert updated.description == "New description"

    def test_update_priority(self):
        """Test updating task priority."""
        service = TaskService()
        task = service.add_task("Test task")

        updated = service.update_task(task.id, priority="high")

        assert updated is not None
        assert updated.priority == "high"

    def test_update_category(self):
        """Test updating task category."""
        service = TaskService()
        task = service.add_task("Test task")

        updated = service.update_task(task.id, category="work")

        assert updated is not None
        assert updated.category == "work"

    def test_update_multiple_fields(self):
        """Test updating multiple fields at once."""
        service = TaskService()
        task = service.add_task("Test task")

        updated = service.update_task(
            task.id,
            title="New title",
            description="New description",
            priority="low",
            category="personal",
        )

        assert updated is not None
        assert updated.title == "New title"
        assert updated.description == "New description"
        assert updated.priority == "low"
        assert updated.category == "personal"

    def test_update_nonexistent_task(self):
        """Test updating a non-existent task."""
        service = TaskService()

        result = service.update_task(999, title="New title")

        assert result is None

    def test_update_invalid_priority(self):
        """Test updating with invalid priority."""
        service = TaskService()
        task = service.add_task("Test task")

        with pytest.raises(ValueError, match="Priority must be"):
            service.update_task(task.id, priority="urgent")


class TestUpdateCLI:
    """CLI tests for update command."""

    def test_cli_update_title(self, capsys):
        """Test updating task title via CLI."""
        cli = TaskCLI()
        cli.run(["add", "Original title"])
        cli.run(["update", "1", "--title", "Updated title"])

        captured = capsys.readouterr()
        assert "updated" in captured.out

    def test_cli_update_priority(self, capsys):
        """Test updating task priority via CLI."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])
        result = cli.run(["update", "1", "-p", "high"])

        assert result == 0
        captured = capsys.readouterr()
        assert "high" in captured.out

    def test_cli_update_category(self, capsys):
        """Test updating task category via CLI."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])
        result = cli.run(["update", "1", "-c", "work"])

        assert result == 0
        captured = capsys.readouterr()
        assert "work" in captured.out

    def test_cli_update_nonexistent(self, capsys):
        """Test updating a non-existent task."""
        cli = TaskCLI()
        result = cli.run(["update", "999", "--title", "New title"])

        assert result == 1
        captured = capsys.readouterr()
        assert "not found" in captured.err
