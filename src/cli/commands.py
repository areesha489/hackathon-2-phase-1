"""CLI commands for the Task Management Console App.

Provides command-line interface for all task management operations.
"""

import argparse
import sys
from typing import Optional

from src.lib.formatters import (
    format_error_message,
    format_search_results,
    format_success_message,
    format_task_created_message,
    format_task_deleted_message,
    format_task_status_message,
    format_task_table,
    format_task_updated_message,
    format_task_for_display,
)
from src.lib.validators import validate_task_id
from src.services.task_service import TaskService


class TaskCLI:
    """CLI handler for task management commands."""

    def __init__(self, service: Optional[TaskService] = None) -> None:
        """Initialize CLI with an optional TaskService."""
        self._service = service or TaskService()

    @property
    def service(self) -> TaskService:
        """Get the service instance."""
        return self._service

    def run(self, args: Optional[list[str]] = None) -> int:
        """Run the CLI with arguments.

        Args:
            args: Command line arguments (uses sys.argv if None).

        Returns:
            Exit code (0 for success, 1 for error, 2 for usage error).
        """
        parser = self._create_parser()
        parsed_args = parser.parse_args(args)

        if hasattr(parsed_args, "func"):
            try:
                return parsed_args.func(parsed_args)
            except ValueError as e:
                print(format_error_message(str(e)), file=sys.stderr)
                return 1
        else:
            parser.print_help()
            return 0

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create the argument parser with all commands."""
        parser = argparse.ArgumentParser(
            prog="todo",
            description="Task Management Console App - Manage your tasks from the command line",
        )
        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        # Add command
        self._add_add_command(subparsers)

        # List command
        self._add_list_command(subparsers)

        # View command
        self._add_view_command(subparsers)

        # Complete command
        self._add_complete_command(subparsers)

        # Update command
        self._add_update_command(subparsers)

        # Delete command
        self._add_delete_command(subparsers)

        # Search command
        self._add_search_command(subparsers)

        return parser

    def _add_add_command(self, subparsers) -> None:
        """Add 'add' command to subparsers."""
        cmd = subparsers.add_parser("add", help="Create a new task")
        cmd.add_argument("title", help="Task title (required)")
        cmd.add_argument("-d", "--description", help="Task description")
        cmd.add_argument(
            "-p",
            "--priority",
            choices=["high", "medium", "low"],
            help="Task priority",
        )
        cmd.add_argument("-c", "--category", help="Task category")
        cmd.set_defaults(func=self._cmd_add)

    def _add_list_command(self, subparsers) -> None:
        """Add 'list' command to subparsers."""
        cmd = subparsers.add_parser("list", help="List all tasks")
        cmd.add_argument(
            "--status",
            choices=["pending", "completed"],
            help="Filter by completion status",
        )
        cmd.add_argument(
            "--priority",
            choices=["high", "medium", "low"],
            help="Filter by priority",
        )
        cmd.add_argument("--category", help="Filter by category")
        cmd.add_argument(
            "--sort",
            choices=["priority", "date", "title"],
            default="date",
            help="Sort order (default: date)",
        )
        cmd.set_defaults(func=self._cmd_list)

    def _add_view_command(self, subparsers) -> None:
        """Add 'view' command to subparsers."""
        cmd = subparsers.add_parser("view", help="View task details")
        cmd.add_argument("id", help="Task ID")
        cmd.set_defaults(func=self._cmd_view)

    def _add_complete_command(self, subparsers) -> None:
        """Add 'complete' command to subparsers."""
        cmd = subparsers.add_parser("complete", help="Toggle task completion status")
        cmd.add_argument("id", help="Task ID")
        cmd.set_defaults(func=self._cmd_complete)

    def _add_update_command(self, subparsers) -> None:
        """Add 'update' command to subparsers."""
        cmd = subparsers.add_parser("update", help="Update task details")
        cmd.add_argument("id", help="Task ID")
        cmd.add_argument("--title", help="New task title")
        cmd.add_argument("-d", "--description", help="New description")
        cmd.add_argument(
            "-p",
            "--priority",
            choices=["high", "medium", "low"],
            help="New priority",
        )
        cmd.add_argument("-c", "--category", help="New category")
        cmd.set_defaults(func=self._cmd_update)

    def _add_delete_command(self, subparsers) -> None:
        """Add 'delete' command to subparsers."""
        cmd = subparsers.add_parser("delete", help="Delete a task")
        cmd.add_argument("id", help="Task ID")
        cmd.add_argument(
            "--confirm",
            action="store_true",
            help="Skip confirmation prompt",
        )
        cmd.set_defaults(func=self._cmd_delete)

    def _add_search_command(self, subparsers) -> None:
        """Add 'search' command to subparsers."""
        cmd = subparsers.add_parser("search", help="Search tasks by keyword")
        cmd.add_argument("keyword", help="Search keyword")
        cmd.set_defaults(func=self._cmd_search)

    def _cmd_add(self, args) -> int:
        """Handle 'add' command."""
        task = self._service.add_task(
            title=args.title,
            description=args.description,
            priority=args.priority,
            category=args.category,
        )
        print(format_task_created_message(task))
        return 0

    def _cmd_list(self, args) -> int:
        """Handle 'list' command."""
        # Filter tasks
        status = None
        if args.status == "pending":
            status = False
        elif args.status == "completed":
            status = True

        tasks = self._service.filter_tasks(
            status=status,
            priority=args.priority,
            category=args.category,
        )

        # Sort tasks
        tasks = self._service.sort_tasks(tasks, by=args.sort)

        # Display
        if not tasks:
            print("No tasks found.")
        else:
            print(format_task_table(tasks))
        return 0

    def _cmd_view(self, args) -> int:
        """Handle 'view' command."""
        try:
            task_id = validate_task_id(args.id)
        except ValueError as e:
            print(format_error_message(str(e)), file=sys.stderr)
            return 2

        task = self._service.get_task_by_id(task_id)
        if task is None:
            print(
                format_error_message(f"Task with ID {task_id} not found"),
                file=sys.stderr,
            )
            return 1

        print(format_task_for_display(task))
        return 0

    def _cmd_complete(self, args) -> int:
        """Handle 'complete' command."""
        try:
            task_id = validate_task_id(args.id)
        except ValueError as e:
            print(format_error_message(str(e)), file=sys.stderr)
            return 2

        task = self._service.toggle_complete(task_id)
        if task is None:
            print(
                format_error_message(f"Task with ID {task_id} not found"),
                file=sys.stderr,
            )
            return 1

        print(format_task_status_message(task_id, task.completed))
        return 0

    def _cmd_update(self, args) -> int:
        """Handle 'update' command."""
        try:
            task_id = validate_task_id(args.id)
        except ValueError as e:
            print(format_error_message(str(e)), file=sys.stderr)
            return 2

        task = self._service.update_task(
            task_id=task_id,
            title=args.title,
            description=args.description,
            priority=args.priority,
            category=args.category,
        )
        if task is None:
            print(
                format_error_message(f"Task with ID {task_id} not found"),
                file=sys.stderr,
            )
            return 1

        print(format_task_updated_message(task_id))
        return 0

    def _cmd_delete(self, args) -> int:
        """Handle 'delete' command."""
        try:
            task_id = validate_task_id(args.id)
        except ValueError as e:
            print(format_error_message(str(e)), file=sys.stderr)
            return 2

        # Check if task exists
        task = self._service.get_task_by_id(task_id)
        if task is None:
            print(
                format_error_message(f"Task with ID {task_id} not found"),
                file=sys.stderr,
            )
            return 1

        # Confirmation
        if not args.confirm:
            response = input(f"Delete task {task_id} - {task.title}? [y/N]: ")
            if response.lower() != "y":
                print("Cancelled.")
                return 0

        success = self._service.delete_task(task_id)
        if success:
            print(format_task_deleted_message(task_id))
            return 0
        else:
            print(
                format_error_message(f"Failed to delete task {task_id}"),
                file=sys.stderr,
            )
            return 1

    def _cmd_search(self, args) -> int:
        """Handle 'search' command."""
        tasks = self._service.search_tasks(args.keyword)
        print(format_search_results(tasks, args.keyword))
        return 0


def main() -> int:
    """Entry point for the CLI."""
    cli = TaskCLI()
    return cli.run()


if __name__ == "__main__":
    sys.exit(main())
