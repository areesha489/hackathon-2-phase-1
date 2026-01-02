"""Integration tests for sort functionality."""

import pytest

from src.cli.commands import TaskCLI
from src.services.task_service import TaskService


class TestSortIntegration:
    """Integration tests for sort functionality."""

    def test_sort_by_priority(self):
        """Test sorting by priority (high > medium > low > none)."""
        service = TaskService()
        service.add_task("Low", priority="low")
        service.add_task("None")
        service.add_task("High", priority="high")
        service.add_task("Medium", priority="medium")

        tasks = service.sort_tasks(service.get_all_tasks(), by="priority")

        assert tasks[0].title == "High"
        assert tasks[1].title == "Medium"
        assert tasks[2].title == "Low"
        assert tasks[3].title == "None"

    def test_sort_by_title(self):
        """Test sorting alphabetically by title."""
        service = TaskService()
        service.add_task("Zebra")
        service.add_task("Apple")
        service.add_task("Banana")

        tasks = service.sort_tasks(service.get_all_tasks(), by="title")

        assert tasks[0].title == "Apple"
        assert tasks[1].title == "Banana"
        assert tasks[2].title == "Zebra"

    def test_sort_by_title_case_insensitive(self):
        """Test sorting is case insensitive."""
        service = TaskService()
        service.add_task("zebra")
        service.add_task("Apple")
        service.add_task("banana")

        tasks = service.sort_tasks(service.get_all_tasks(), by="title")

        assert tasks[0].title == "Apple"
        assert tasks[1].title == "banana"
        assert tasks[2].title == "zebra"

    def test_sort_default_is_date(self):
        """Test default sort is by date (creation order)."""
        service = TaskService()
        first = service.add_task("First")
        second = service.add_task("Second")
        third = service.add_task("Third")

        tasks = service.sort_tasks(service.get_all_tasks(), by="date")

        assert tasks[0].id == first.id
        assert tasks[1].id == second.id
        assert tasks[2].id == third.id

    def test_sort_empty_list(self):
        """Test sorting empty list returns empty list."""
        service = TaskService()
        tasks = service.sort_tasks(service.get_all_tasks(), by="priority")

        assert tasks == []


class TestSortCLI:
    """CLI tests for sort functionality."""

    def test_cli_list_sort_by_priority(self, capsys):
        """Test list command with priority sort."""
        cli = TaskCLI()
        cli.run(["add", "Low", "-p", "low"])
        cli.run(["add", "High", "-p", "high"])
        cli.run(["add", "Medium", "-p", "medium"])

        result = cli.run(["list", "--sort", "priority"])

        assert result == 0
        captured = capsys.readouterr()
        output = captured.out
        # High should come first
        high_pos = output.find("High")
        medium_pos = output.find("Medium")
        low_pos = output.find("Low")
        assert high_pos < medium_pos < low_pos

    def test_cli_list_sort_by_title(self, capsys):
        """Test list command with title sort."""
        cli = TaskCLI()
        cli.run(["add", "Zebra"])
        cli.run(["add", "Apple"])
        cli.run(["add", "Banana"])

        result = cli.run(["list", "--sort", "title"])

        assert result == 0
        captured = capsys.readouterr()
        output = captured.out
        apple_pos = output.find("Apple")
        banana_pos = output.find("Banana")
        zebra_pos = output.find("Zebra")
        assert apple_pos < banana_pos < zebra_pos

    def test_cli_list_default_sort(self, capsys):
        """Test list command uses default sort (date)."""
        cli = TaskCLI()
        cli.run(["add", "Second"])
        cli.run(["add", "First"])
        cli.run(["add", "Third"])

        result = cli.run(["list"])

        assert result == 0
        captured = capsys.readouterr()
        output = captured.out
        # Should be in creation order
        second_pos = output.find("Second")
        first_pos = output.find("First")
        third_pos = output.find("Third")
        assert second_pos < first_pos < third_pos
