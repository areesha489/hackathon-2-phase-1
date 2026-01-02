#!/usr/bin/env python3
"""Entry point for the Task Management Console App."""

import sys

from src.cli.commands import main

if __name__ == "__main__":
    sys.exit(main())
