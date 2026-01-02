"""Integration tests for complete task workflow."""

import pytest

from src.cli.commands import TaskCLI
from src.services.task_service import TaskService


class TestCompleteTaskIntegration:
    """Integration tests for completing tasks."""

    def test_complete_pending_task(self):
        """Test marking a pending task as complete."""
        service = TaskService()
        task = service.add_task("Test task")

        assert task.completed is False

        updated = service.toggle_complete(task.id)

        assert updated is not None
        assert updated.completed is True

    def test_complete_completed_task(self):
        """Test marking a completed task as pending (toggle)."""
        service = TaskService()
        task = service.add_task("Test task")
        service.toggle_complete(task.id)

        # Toggle again
        updated = service.toggle_complete(task.id)

        assert updated is not None
        assert updated.completed is False

    def test_complete_nonexistent_task(self):
        """Test completing a non-existent task returns None."""
        service = TaskService()

        result = service.toggle_complete(999)

        assert result is None


class TestCompleteCLI:
    """CLI tests for complete command."""

    def test_cli_complete_pending(self, capsys):
        """Test completing a pending task."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])
        cli.run(["complete", "1"])

        captured = capsys.readouterr()
        assert "completed" in captured.out

    def test_cli_complete_toggles(self, capsys):
        """Test that complete command toggles status."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])

        # First complete
        cli.run(["complete", "1"])
        # Complete again (should toggle back)
        cli.run(["complete", "1"])

        captured = capsys.readouterr()
        assert "pending" in captured.out

    def test_cli_complete_nonexistent(self, capsys):
        """Test completing a non-existent task shows error."""
        cli = TaskCLI()
        cli.run(["complete", "999"])

        captured = capsys.readouterr()
        assert "not found" in captured.out
        assert cli.run(["complete", "999"]) == 1

    def test_cli_complete_invalid_id(self, capsys):
        """Test completing with invalid ID format."""
        cli = TaskCLI()
        result = cli.run(["complete", "abc"])

        assert result == 2  # Usage error
        captured = capsys.readouterr()
        assert "positive integer" in captured.err
