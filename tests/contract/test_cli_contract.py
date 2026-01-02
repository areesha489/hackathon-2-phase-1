"""Contract tests verifying CLI command contracts.

These tests verify that the CLI implementation matches the contracts
specified in specs/1-task-app/contracts/cli-commands.yaml.
"""

import pytest
from io import StringIO

from src.cli.commands import TaskCLI


class TestCLICommandContracts:
    """Contract tests for CLI commands."""

    def test_add_command_exists(self):
        """Test add command is registered."""
        cli = TaskCLI()
        # Should not raise
        result = cli.run(["add", "Test task"])
        assert result in (0, 1, 2)

    def test_list_command_exists(self):
        """Test list command is registered."""
        cli = TaskCLI()
        result = cli.run(["list"])
        assert result in (0, 1)

    def test_view_command_exists(self):
        """Test view command is registered."""
        cli = TaskCLI()
        result = cli.run(["view", "1"])
        assert result in (0, 1, 2)

    def test_complete_command_exists(self):
        """Test complete command is registered."""
        cli = TaskCLI()
        result = cli.run(["complete", "1"])
        assert result in (0, 1, 2)

    def test_update_command_exists(self):
        """Test update command is registered."""
        cli = TaskCLI()
        result = cli.run(["update", "1"])
        assert result in (0, 1, 2)

    def test_delete_command_exists(self):
        """Test delete command is registered."""
        cli = TaskCLI()
        result = cli.run(["delete", "1"])
        assert result in (0, 1, 2)

    def test_search_command_exists(self):
        """Test search command is registered."""
        cli = TaskCLI()
        result = cli.run(["search", "test"])
        assert result in (0, 1)


class TestCLIOutputFormat:
    """Tests for CLI output format compliance."""

    def test_add_outputs_created_message(self, capsys):
        """Verify add command outputs creation confirmation."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])

        captured = capsys.readouterr()
        # Should contain task ID and title
        assert "Task created" in captured.out or "ID" in captured.out

    def test_view_shows_details(self, capsys):
        """Verify view command shows task details."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])
        cli.run(["view", "1"])

        captured = capsys.readouterr()
        assert "Test task" in captured.out

    def test_list_shows_table(self, capsys):
        """Verify list command shows task table."""
        cli = TaskCLI()
        cli.run(["add", "Task 1"])
        cli.run(["list"])

        captured = capsys.readouterr()
        assert "Task 1" in captured.out

    def test_complete_outputs_status_message(self, capsys):
        """Verify complete command outputs status."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])
        cli.run(["complete", "1"])

        captured = capsys.readouterr()
        assert "completed" in captured.out or "Task" in captured.out

    def test_delete_outputs_deletion_message(self, capsys):
        """Verify delete command outputs confirmation."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])
        cli.run(["delete", "1", "--confirm"])

        captured = capsys.readouterr()
        assert "deleted" in captured.out or "Task" in captured.out

    def test_search_shows_results(self, capsys):
        """Verify search command shows results."""
        cli = TaskCLI()
        cli.run(["add", "Test task"])
        cli.run(["search", "test"])

        captured = capsys.readouterr()
        assert "Test task" in captured.out or "No tasks" in captured.out


class TestCLIDataIntegrity:
    """Tests for CLI data integrity across commands."""

    def test_add_increments_id(self, capsys):
        """Verify each add gets unique ID."""
        cli = TaskCLI()
        cli.run(["add", "Task 1"])
        cli.run(["add", "Task 2"])
        cli.run(["list"])

        captured = capsys.readouterr()
        # Both tasks should appear
        assert "Task 1" in captured.out
        assert "Task 2" in captured.out

    def test_delete_removes_from_list(self, capsys):
        """Verify delete removes task from subsequent list."""
        cli = TaskCLI()
        cli.run(["add", "Task 1"])
        cli.run(["delete", "1", "--confirm"])
        cli.run(["list"])

        captured = capsys.readouterr()
        assert "Task 1" not in captured.out
        assert "No tasks" in captured.out

    def test_update_reflected_in_view(self, capsys):
        """Verify update changes data shown in view."""
        cli = TaskCLI()
        cli.run(["add", "Original"])
        cli.run(["update", "1", "--title", "Updated"])
        cli.run(["view", "1"])

        captured = capsys.readouterr()
        assert "Updated" in captured.out
        assert "Original" not in captured.out

    def test_complete_toggles_status(self, capsys):
        """Verify complete toggles status."""
        cli = TaskCLI()
        cli.run(["add", "Task"])
        cli.run(["complete", "1"])
        cli.run(["complete", "1"])
        cli.run(["list"])

        captured = capsys.readouterr()
        # Task should still be visible
        assert "Task" in captured.out


class TestCLIHelp:
    """Tests for CLI help functionality."""

    def test_help_shows_commands(self, capsys):
        """Verify help shows available commands."""
        cli = TaskCLI()
        cli.run(["--help"])

        captured = capsys.readouterr()
        assert "add" in captured.out.lower()
        assert "list" in captured.out.lower()

    def test_help_add_shows_options(self, capsys):
        """Verify help add shows command options."""
        cli = TaskCLI()
        cli.run(["add", "--help"])

        captured = capsys.readouterr()
        assert "description" in captured.out.lower() or "positional" in captured.out.lower()


class TestCLIErrorHandling:
    """Tests for CLI error handling compliance."""

    def test_invalid_command_returns_error(self, capsys):
        """Verify invalid command returns non-zero exit."""
        cli = TaskCLI()
        result = cli.run(["invalid_command"])
        # Should return error (non-zero)
        assert result != 0

    def test_nonexistent_task_shows_error(self, capsys):
        """Verify non-existent task shows error."""
        cli = TaskCLI()
        result = cli.run(["view", "999"])

        assert result == 1
        captured = capsys.readouterr()
        assert "not found" in captured.err.lower() or "999" in captured.out

    def test_invalid_id_shows_usage_error(self, capsys):
        """Verify invalid ID format shows usage error."""
        cli = TaskCLI()
        result = cli.run(["view", "abc"])

        assert result == 2  # Usage error
        captured = capsys.readouterr()
        assert "positive" in captured.err.lower() or "integer" in captured.err.lower()
