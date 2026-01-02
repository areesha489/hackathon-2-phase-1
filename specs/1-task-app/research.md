# Research: Task Management Console App (Phase I – In-Memory)

**Feature**: 1-task-app
**Date**: 2026-01-01

## Technical Decisions

### CLI Framework Choice

**Decision**: Use Python `argparse` (stdlib)

**Rationale**:
- No external dependencies required (matches Constitution principle: minimal dependencies)
- Sufficient for simple command-line interface
- Built-in help generation and argument validation
- Cross-platform compatible

**Alternatives considered**:
- `click` - More features but adds dependency
- `typer` - Modern but requires Click as dependency
- `sys.argv` - Too primitive, error-prone

### Task ID Generation

**Decision**: Auto-incrementing integer starting from 1

**Rationale**:
- Simple and predictable
- IDs never reused even after deletion (prevents confusion)
- Gap-free numbering not required (simpler implementation)

**Implementation**:
```python
_next_id = 1
def generate_id() -> int:
    global _next_id
    current = _next_id
    _next_id += 1
    return current
```

### Priority Ordering

**Decision**: High > Medium > Low (descending importance)

**Rationale**:
- Natural ordering matches user mental model
- Easy to sort and filter
- Consistent with most productivity tools

### Search Implementation

**Decision**: Case-insensitive substring match in title and description

**Rationale**:
- Simple to implement and understand
- Case-insensitive reduces user frustration
- Substring match finds partial matches

**Implementation**:
```python
def search_tasks(tasks: list[Task], keyword: str) -> list[Task]:
    keyword_lower = keyword.lower()
    return [t for t in tasks if keyword_lower in t.title.lower()
            or keyword_lower in (t.description or "").lower()]
```

### Sorting Strategy

**Decision**: Multi-key sort with primary and secondary sort options

**Rationale**:
- Flexible but simple
- Default sort by creation time (stable)
- Priority sort uses predefined order

**Sort precedence**:
1. Priority (high > medium > low > none)
2. Due date (earlier first)
3. Creation time (earlier first)
4. Title (alphabetical)

### Output Formatting

**Decision**: Tabular display with aligned columns

**Rationale**:
- Readable at a glance
- Fits console width constraints
- Clear visual hierarchy

**Example output**:
```
ID  Title          Category  Priority  Status
1   Buy groceries  personal  high      pending
2   Call mom       personal  medium    completed
```

### Error Handling

**Decision**: Return codes and stderr messages

**Rationale**:
- Script-friendly (check `$?` after command)
- Consistent with Unix conventions
- Clear separation of output streams

**Exit codes**:
- 0: Success
- 1: General error (invalid input, task not found)
- 2: Usage error (missing required arguments)

### Input Validation

**Decision**: Validate at CLI layer, reject before processing

**Rationale**:
- Fail fast, user feedback immediately
- Prevents invalid state in task list
- Clear error messages guide correction

**Validation rules**:
- Title: Non-empty string, max 200 characters
- Description: Optional, max 2000 characters
- Priority: One of [high, medium, low] or None
- Category: Optional string, max 50 characters
- ID: Positive integer, must exist

## Architecture Patterns

### Service Layer Pattern

Separates business logic from CLI concerns:

```
CLI (commands.py) → Service (task_service.py) → Model (task.py)
```

Benefits:
- Business logic testable without CLI
- Multiple interfaces could use same service
- Clear data flow

### Repository Pattern (In-Memory)

Single task list as source of truth:

```python
class TaskRepository:
    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id = 1
```

## Open Questions Resolved

| Question | Resolution |
|----------|------------|
| How to handle task list persistence? | Not persisted in Phase I |
| How to handle very long output? | No pagination (out of scope for Phase I) |
| How to confirm delete? | User must use `--confirm` flag |
| What about undo? | Out of scope for Phase I |

## Dependencies

Only production dependency is Python 3.11+ (stdlib).

Testing dependencies:
- pytest (testing framework)
- pytest-cov (coverage reporting)

## References

- Python argparse docs: https://docs.python.org/3/library/argparse.html
- PEP 8 Style Guide: https://peps.python.org/pep-0008/
- pytest documentation: https://docs.pytest.org/
