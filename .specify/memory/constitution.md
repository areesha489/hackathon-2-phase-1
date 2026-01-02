# Todo CLI In-Memory Python App Constitution

## Core Principles

### I. Spec-Driven Development
All code generated via Claude Code; no manual coding permitted. Every feature, bug fix, or enhancement MUST originate from a documented specification. The specification serves as the authoritative source of truth—implementation follows specification exactly, with no ad-hoc additions or deviations.

### II. Modularity
Each feature implemented as an independent, testable function. Functions MUST have single responsibility, clear inputs/outputs, and no hidden side effects. Dependencies between features MUST be explicit and minimal. This enables isolated testing, easier maintenance, and future extensibility.

### III. Clarity
CLI interactions are intuitive and user-friendly. Command structure, arguments, and outputs MUST follow consistent patterns. Error messages MUST be actionable—telling users what went wrong and how to fix it. User experience takes priority over clever shortcuts.

### IV. Reproducibility
Behavior fully defined by specs. Given the same inputs and state, the application MUST produce identical outputs. No randomness in core logic; no hidden state beyond the in-memory task list. This ensures predictable behavior for users and deterministic testing.

### V. Organization
Tasks categorized and searchable. The system MUST support categories, priorities, and status tracking. Users MUST be able to find tasks efficiently through search and filter operations. Metadata supports task management without manual reorganization.

### VI. Test Coverage
All features require corresponding tests. Every function MUST have unit tests covering normal paths and edge cases. Integration tests verify end-to-end CLI workflows. Tests MUST pass before any feature is considered complete.

## Feature Requirements

### Task Management Operations
The application MUST support these core operations:
- **Add Task**: Create new tasks with title, description, optional category, optional priority (high/medium/low)
- **View Task List**: Display all tasks showing ID, title, category, priority, and completion status
- **Update Task**: Modify title, description, category, or priority of existing tasks
- **Delete Task**: Remove tasks by ID
- **Mark Complete**: Toggle task completion status between pending and completed
- **Search Tasks**: Find tasks by keyword matching in title or description
- **Filter Tasks**: View tasks filtered by category, priority, or status (pending/completed)

### Data Storage
In-memory list of task dictionaries with the following schema:
```python
{
    "id": int,
    "title": str,
    "description": str,
    "category": str | None,
    "priority": str | None,  # "high", "medium", or "low"
    "completed": bool
}
```

## Development Workflow

All changes MUST follow the Spec-Driven Development cycle:
1. **Specification**: Write feature specification in `specs/<feature>/spec.md`
2. **Plan**: Create implementation plan in `specs/<feature>/plan.md`
3. **Tasks**: Generate testable tasks in `specs/<feature>/tasks.md`
4. **Implementation**: Execute tasks using TDD (Red-Green-Refactor)
5. **Validation**: Verify all tests pass and acceptance criteria met

No code is written without a corresponding specification. No specification is modified without updating all dependent artifacts.

## Code Quality Standards

### Python Conventions
- PEP 8 style guidelines, enforced via linter
- Type hints for all function signatures
- Docstrings following Google style format
- No hardcoded values—use constants or configuration

### Testing Requirements
- Unit tests for each function (minimum 80% coverage for new code)
- Integration tests for CLI workflows
- Tests MUST be idempotent and independent
- Use `pytest` as the test framework

### Error Handling
- Invalid input MUST produce a clear error message
- Errors MUST not crash the application
- All errors written to stderr with appropriate exit codes

## Governance

This constitution supersedes all other development practices. Amendments follow this process:

1. **Proposal**: Document proposed changes with rationale
2. **Impact Analysis**: Assess impact on existing specs, plans, and code
3. **Review**: Review by project maintainers
4. **Approval**: Consensus required for ratification
5. **Migration**: Update all affected artifacts within 48 hours of approval

Version increments follow semantic versioning:
- **MAJOR**: Principle removal or backward-incompatible change
- **MINOR**: New principle or significant expanded guidance
- **PATCH**: Clarifications, wording improvements, typo fixes

All team members MUST verify compliance with these principles in code reviews.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
