"""Integration tests for search and filter features."""

import pytest

from src.cli.commands import TaskCLI
from src.services.task_service import TaskService


class TestSearchIntegration:
    """Integration tests for search functionality."""

    def test_search_title_match(self):
        """Test searching matches in title."""
        service = TaskService()
        service.add_task("Buy groceries")
        service.add_task("Cook dinner")
        service.add_task("Clean house")

        results = service.search_tasks("buy")
        assert len(results) == 1
        assert results[0].title == "Buy groceries"

    def test_search_description_match(self):
        """Test searching matches in description."""
        service = TaskService()
        service.add_task("Task 1", description="Important meeting")
        service.add_task("Task 2", description="Quick call")

        results = service.search_tasks("meeting")
        assert len(results) == 1
        assert results[0].description == "Important meeting"

    def test_search_case_insensitive(self):
        """Test search is case insensitive."""
        service = TaskService()
        service.add_task("BUY GROCERIES")
        service.add_task("Buy groceries")

        results = service.search_tasks("buy")
        assert len(results) == 2

    def test_search_no_matches(self):
        """Test search returns empty when no matches."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        results = service.search_tasks("nonexistent")
        assert results == []

    def test_search_partial_match(self):
        """Test search matches partial words."""
        service = TaskService()
        service.add_task("Programming task")

        results = service.search_tasks("gram")
        assert len(results) == 1


class TestFilterIntegration:
    """Integration tests for filter functionality."""

    def test_filter_by_pending_status(self):
        """Test filtering by pending status."""
        service = TaskService()
        pending1 = service.add_task("Pending 1")
        pending2 = service.add_task("Pending 2")
        service.add_task("Completed", completed=True)

        results = service.filter_tasks(status=False)
        assert len(results) == 2
        assert pending1.id in [r.id for r in results]
        assert pending2.id in [r.id for r in results]

    def test_filter_by_completed_status(self):
        """Test filtering by completed status."""
        service = TaskService()
        service.add_task("Pending")
        completed = service.add_task("Completed", completed=True)

        results = service.filter_tasks(status=True)
        assert len(results) == 1
        assert results[0].id == completed.id

    def test_filter_by_priority(self):
        """Test filtering by priority."""
        service = TaskService()
        service.add_task("High 1", priority="high")
        service.add_task("High 2", priority="high")
        service.add_task("Low 1", priority="low")

        results = service.filter_tasks(priority="high")
        assert len(results) == 2

    def test_filter_by_category(self):
        """Test filtering by category."""
        service = TaskService()
        service.add_task("Work 1", category="work")
        service.add_task("Work 2", category="work")
        service.add_task("Home 1", category="home")

        results = service.filter_tasks(category="work")
        assert len(results) == 2

    def test_filter_combined(self):
        """Test filtering by multiple criteria."""
        service = TaskService()
        service.add_task("Task 1", priority="high", category="work")
        service.add_task("Task 2", priority="high", category="home")
        service.add_task("Task 3", priority="low", category="work")

        results = service.filter_tasks(priority="high", category="work")
        assert len(results) == 1
        assert results[0].title == "Task 1"


class TestSearchFilterCLI:
    """CLI tests for search and filter commands."""

    def test_cli_search(self, capsys):
        """Test search command via CLI."""
        cli = TaskCLI()
        cli.run(["add", "Buy groceries", "-d", "Get milk and bread"])
        cli.run(["add", "Clean house"])

        result = cli.run(["search", "groceries"])

        assert result == 0
        captured = capsys.readouterr()
        assert "Buy groceries" in captured.out
        assert "Clean house" not in captured.out

    def test_cli_search_no_results(self, capsys):
        """Test search command with no results."""
        cli = TaskCLI()
        cli.run(["add", "Task"])

        result = cli.run(["search", "nonexistent"])

        assert result == 0
        captured = capsys.readouterr()
        assert "No tasks found" in captured.out

    def test_cli_list_filter_status(self, capsys):
        """Test list command with status filter."""
        cli = TaskCLI()
        cli.run(["add", "Task 1"])
        cli.run(["add", "Task 2"])
        cli.run(["complete", "1"])

        result = cli.run(["list", "--status", "completed"])

        assert result == 0
        captured = capsys.readouterr()
        assert "Task 1" in captured.out
        assert "Task 2" not in captured.out

    def test_cli_list_filter_priority(self, capsys):
        """Test list command with priority filter."""
        cli = TaskCLI()
        cli.run(["add", "High task", "-p", "high"])
        cli.run(["add", "Low task", "-p", "low"])

        result = cli.run(["list", "--priority", "high"])

        assert result == 0
        captured = capsys.readouterr()
        assert "High task" in captured.out
        assert "Low task" not in captured.out
