---
description: "Task list for Task Management Console App (Phase I – In-Memory)"
---

# Tasks: Task Management Console App (Phase I – In-Memory)

**Input**: Design documents from `/specs/1-task-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/
**Feature Branch**: `1-task-app`

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths assume single project structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure per plan.md
- [X] T002 Initialize Python project with pyproject.toml
- [X] T003 Create requirements.txt with pytest dependency
- [X] T004 [P] Configure PEP 8 linting in pyproject.toml

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Create Task dataclass in src/models/task.py
- [X] T006 Create TaskRepository class in src/models/task.py
- [X] T007 [P] Create input validation utilities in src/lib/validators.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) MVP

**Goal**: Users can create new tasks with title, description, optional priority, and optional category

**Independent Test**: Can be tested by creating a task with all fields and verifying it appears in the task list with correct values

### Implementation for User Story 1

- [X] T008 [P] [US1] Create TaskService.add_task method in src/services/task_service.py
- [X] T009 [US1] Implement add CLI command in src/cli/commands.py
- [X] T010 [US1] Add success message formatting in src/lib/formatters.py
- [X] T011 [US1] Write integration test for add workflow in tests/integration/test_add_task.py

**Checkpoint**: User Story 1 complete - can add tasks to the system

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can see a list of all tasks with their details

**Independent Test**: Can be tested by adding tasks and verifying the view command displays all tasks with correct formatting

### Implementation for User Story 2

- [X] T012 [P] [US2] Create TaskService.get_all_tasks method in src/services/task_service.py
- [X] T013 [US2] Implement list CLI command in src/cli/commands.py
- [X] T014 [US2] Create task table formatter in src/lib/formatters.py
- [X] T015 [US2] Write integration test for list workflow in tests/integration/test_list_tasks.py

**Checkpoint**: User Stories 1 AND 2 complete - can add and view tasks

---

## Phase 5: User Story 3 - Mark Task as Complete (Priority: P1)

**Goal**: Users can toggle task completion status

**Independent Test**: Can be tested by marking a task complete and verifying the status changes

### Implementation for User Story 3

- [X] T016 [P] [US3] Create TaskService.toggle_complete method in src/services/task_service.py
- [X] T017 [US3] Implement complete CLI command in src/cli/commands.py
- [X] T018 [US3] Write integration test for complete workflow in tests/integration/test_complete_task.py

**Checkpoint**: Core CRUD operations (Create, Read, Update Status) working

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P1)

**Goal**: Users can remove tasks by ID

**Independent Test**: Can be tested by deleting a task and verifying it no longer appears in any view

### Implementation for User Story 4

- [X] T019 [P] [US4] Create TaskService.delete_task method in src/services/task_service.py
- [X] T020 [US4] Implement delete CLI command with --confirm flag in src/cli/commands.py
- [X] T021 [US4] Write integration test for delete workflow in tests/integration/test_delete_task.py

**Checkpoint**: Full CRUD (Create, Read, Update, Delete) implemented

---

## Phase 7: User Story 5 - Update Task Details (Priority: P1)

**Goal**: Users can modify task title, description, priority, or category

**Independent Test**: Can be tested by updating a task field and verifying the change is reflected in views

### Implementation for User Story 5

- [X] T022 [P] [US5] Create TaskService.update_task method in src/services/task_service.py
- [X] T023 [US5] Implement update CLI command in src/cli/commands.py
- [X] T024 [US5] Write integration test for update workflow in tests/integration/test_update_task.py

**Checkpoint**: All P1 user stories complete - basic task management functional

---

## Phase 8: User Story 6 - Assign Priorities and Categories (Priority: P2)

**Goal**: Users can assign and update priority levels and categories

**Independent Test**: Can be tested by adding tasks with various priorities and categories and verifying storage

**Note**: Priority/category fields already in Task model from Phase 2; this phase adds enhanced validation

### Implementation for User Story 6

- [X] T025 [P] [US6] Add priority validation function in src/lib/validators.py
- [X] T026 [P] [US6] Add category validation function in src/lib/validators.py
- [X] T027 [US6] Write unit tests for priority/category validation in tests/unit/test_validators.py
- [X] T028 [US6] Write integration test for priority/category in tests/integration/test_priorities_categories.py

---

## Phase 9: User Story 7 - Search and Filter Tasks (Priority: P2)

**Goal**: Users can search by keyword and filter by status, priority, or category

**Independent Test**: Can be tested by creating multiple tasks and verifying search/filter returns only matching tasks

### Implementation for User Story 7

- [X] T029 [P] [US7] Create TaskService.search_tasks method in src/services/task_service.py
- [X] T030 [P] [US7] Create TaskService.filter_tasks method in src/services/task_service.py
- [X] T031 [US7] Implement search CLI command in src/cli/commands.py
- [X] T032 [US7] Implement filter options in list CLI command in src/cli/commands.py
- [X] T033 [US7] Write integration tests for search/filter in tests/integration/test_search_filter.py

---

## Phase 10: User Story 8 - Sort Tasks (Priority: P2)

**Goal**: Users can reorder task list by due date, priority, or alphabetically

**Independent Test**: Can be tested by creating tasks with different priorities/dates and verifying sort order

### Implementation for User Story 8

- [X] T034 [P] [US8] Create TaskService.sort_tasks method in src/services/task_service.py
- [X] T035 [US8] Add --sort option to list CLI command in src/cli/commands.py
- [X] T036 [US8] Write integration test for sort functionality in tests/integration/test_sort_tasks.py

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T037 [P] Write unit tests for Task model in tests/unit/test_task.py
- [X] T038 [P] Write unit tests for TaskService in tests/unit/test_task_service.py
- [X] T039 Create CLI contract tests in tests/contract/test_cli_contract.py
- [X] T040 Run full integration test suite to validate all workflows
- [X] T041 Validate quickstart.md examples work correctly

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-10)**: All depend on Foundational phase completion
  - P1 stories (US1-US5) can proceed in parallel after Phase 2
  - P2 stories (US6-US8) can proceed in parallel after Phase 2
- **Polish (Phase 11)**: Depends on all desired user stories being complete

### User Story Dependencies

| Story | Priority | Depends On | Can Start After |
|-------|----------|------------|-----------------|
| US1 (Add Tasks) | P1 | Phase 2 | Phase 2 complete |
| US2 (View Tasks) | P1 | Phase 2 | Phase 2 complete |
| US3 (Mark Complete) | P1 | Phase 2 | Phase 2 complete |
| US4 (Delete) | P1 | Phase 2 | Phase 2 complete |
| US5 (Update) | P1 | Phase 2 | Phase 2 complete |
| US6 (Priorities/Categories) | P2 | Phase 2 | Phase 2 complete |
| US7 (Search/Filter) | P2 | Phase 2 | Phase 2 complete |
| US8 (Sort) | P2 | Phase 2 | Phase 2 complete |

### Within Each User Story

- Models before services (Task model is in Phase 2)
- Services before CLI commands
- Core implementation before integration tests
- Story complete before moving to polish

### Parallel Opportunities

- Phase 1 tasks T001-T004 can run in parallel
- Phase 2 tasks T005-T007 can run in parallel
- All P1 user stories (US1-US5) can start in parallel after Phase 2
- All P2 user stories (US6-US8) can start in parallel after Phase 2
- Tasks marked [P] within a story can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Execution Example

```bash
# After Phase 2 completes, launch all P1 stories in parallel:
Task: "Implement add CLI command (T009)"
Task: "Implement list CLI command (T013)"
Task: "Implement complete CLI command (T017)"
Task: "Implement delete CLI command (T020)"
Task: "Implement update CLI command (T023)"

# Then launch all P2 stories in parallel:
Task: "Add priority/category validation (T025-T026)"
Task: "Implement search/filter (T029-T032)"
Task: "Implement sort (T034-T035)"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test add task workflow independently
5. Demo basic task creation capability

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add US1 (Add Tasks) → Test → Deploy (MVP - can add tasks)
3. Add US2 (View Tasks) → Test → Deploy (can add + view tasks)
4. Add US3 (Mark Complete) → Test → Deploy (can track completion)
5. Add US4 (Delete) → Test → Deploy (can remove tasks)
6. Add US5 (Update) → Test → Deploy (full CRUD complete)
7. Add P2 features (US6-US8) → Test → Deploy (full feature set)

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: US1 (Add) + US6 (Priority/Category)
   - Developer B: US2 (View) + US7 (Search/Filter)
   - Developer C: US3 (Complete) + US8 (Sort)
   - Developer D: US4 (Delete) + US5 (Update)
3. Stories complete and integrate independently

---

## Task Summary

| Phase | User Story | Task Count | Priority |
|-------|------------|------------|----------|
| 1 | Setup | 4 | - |
| 2 | Foundational | 3 | - |
| 3 | US1: Add Tasks | 4 | P1 |
| 4 | US2: View Tasks | 4 | P1 |
| 5 | US3: Mark Complete | 3 | P1 |
| 6 | US4: Delete | 3 | P1 |
| 7 | US5: Update | 3 | P1 |
| 8 | US6: Priorities/Categories | 4 | P2 |
| 9 | US7: Search/Filter | 5 | P2 |
| 10 | US8: Sort | 3 | P2 |
| 11 | Polish | 5 | - |
| **Total** | | **41** | |

### Parallelizable Tasks

Tasks marked with [P] can be executed in parallel:
- Phase 1: T001, T002, T003, T004
- Phase 2: T005, T006, T007
- US1: T008
- US2: T012
- US3: T016
- US4: T019
- US5: T022
- US6: T025, T026
- US7: T029, T030
- US8: T034
- Polish: T037, T038, T039

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
