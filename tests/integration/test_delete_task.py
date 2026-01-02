"""Integration tests for delete task workflow."""

import pytest

from src.cli.commands import TaskCLI
from src.services.task_service import TaskService


class TestDeleteTaskIntegration:
    """Integration tests for deleting tasks."""

    def test_delete_task(self):
        """Test deleting a task."""
        service = TaskService()
        task = service.add_task("Test task")

        result = service.delete_task(task.id)

        assert result is True
        assert service.get_all_tasks() == []

    def test_delete_nonexistent_task(self):
        """Test deleting a non-existent task."""
        service = TaskService()

        result = service.delete_task(999)

        assert result is False

    def test_delete_updates_remaining_ids(self):
        """Test that deleting a task doesn't affect other task IDs."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        # Delete task 2
        service.delete_task(2)

        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 3


class TestDeleteCLI:
    """CLI tests for delete command."""

    def test_cli_delete_with_confirm_yes(self, monkeypatch, capsys):
        """Test delete with confirmation 'y'."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])

        # Simulate 'y' response
        monkeypatch.setattr("builtins.input", lambda x: "y")
        result = cli.run(["delete", "1"])

        assert result == 0
        captured = capsys.readouterr()
        assert "deleted" in captured.out

    def test_cli_delete_with_confirm_no(self, monkeypatch, capsys):
        """Test delete with confirmation 'n'."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])

        # Simulate 'n' response
        monkeypatch.setattr("builtins.input", lambda x: "n")
        result = cli.run(["delete", "1"])

        assert result == 0
        captured = capsys.readouterr()
        assert "Cancelled" in captured.out

    def test_cli_delete_skip_confirm(self, capsys):
        """Test delete with --confirm flag skips confirmation."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])
        result = cli.run(["delete", "1", "--confirm"])

        assert result == 0
        captured = capsys.readouterr()
        assert "deleted" in captured.out

    def test_cli_delete_nonexistent(self, capsys):
        """Test deleting a non-existent task."""
        cli = TaskCLI()
        result = cli.run(["delete", "999"])

        assert result == 1
        captured = capsys.readouterr()
        assert "not found" in captured.err
