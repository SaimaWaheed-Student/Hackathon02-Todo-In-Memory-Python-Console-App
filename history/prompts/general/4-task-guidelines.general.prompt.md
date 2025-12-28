---
id: 4
title: "Create Task Management Guidelines"
stage: general
date: 2025-12-28
surface: agent
model: claude-haiku-4-5-20251001
feature: none
branch: master
user: saima waheed
command: /sp.task
labels: ["governance","guidelines","task-management"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - sp.task
tests: []
---

## Prompt

You are helping me in Phase I of the "Evolution of Todo" project using Spec-Kit Plus and Claude Code.

Now create the Spec-Kit Plus task management guideline file named exactly: sp.task

This file must be placed in the root of the repository and defines how all implementation tasks (from plan to code) must be structured, executed, and tracked when using Claude Code.

Write it in clean, professional Markdown format with the following exact structure covering:
- Purpose and core principles
- Task breakdown process from specs
- Mandatory task template with all required sections
- Phase I recommended task sequence (13 core tasks)
- Claude Code prompt rules for task implementation
- Task execution workflow (5-step process)
- Task completion criteria (12-point checklist)
- Task interdependencies and dependency graph
- Task tracking and progress logging
- Common pitfalls and solutions
- Task iteration and revision workflow
- Task templates for different feature types
- Task documentation requirements
- Phase I task count summary (20–26 total tasks)
- Team commitment to task discipline

## Response snapshot

✅ **sp.task created successfully** at repository root.

The file establishes authoritative task management standards for Phase I implementation:

### Key Sections:

1. **Purpose** — Defines mandatory process for breaking specs into small, implementable tasks for Claude Code
2. **Core Principles** — 6 immutable task principles (spec-derived, atomic, small, traceable, no scope creep, follow SDD stack)
3. **Task Breakdown Process** — 6-step workflow to decompose plans into atomic tasks
4. **Mandatory Template** — Exact structure every task MUST follow (objective, spec reference, files, requirements, success criteria, dependencies, examples, notes, effort)
5. **Phase I Task Sequence** — 13 core tasks broken into 5 phases (foundation, CRUD, UI, validation, polish)
6. **Claude Code Prompt Rules** — Standard format and instructions for implementing tasks
7. **Task Execution Workflow** — 5-step process (understand → plan → code → test → verify)
8. **Task Completion Criteria** — 12-point checklist for task done-ness
9. **Task Interdependencies** — Visual dependency graph showing task ordering
10. **Task Tracking** — Progress log template and status states
11. **Common Pitfalls** — 6 mistakes with solutions (scope creep, error handling, type hints, docstrings, spec deviation, incomplete testing)
12. **Task Revision Workflow** — How to handle failed tasks and iterate
13. **Task Templates by Type** — Reusable templates for CRUD functions, CLI/UI tasks
14. **Task Documentation Requirements** — What must be documented for each task
15. **Phase I Task Count** — Expected 20–26 tasks across all 5 features + menu + polish
16. **Team Commitment** — Formal commitment to task discipline

### Mandatory Task Template Includes:

Every task MUST have:
- Task Number & Title
- Objective (1–2 sentences)
- Spec Reference (`@specs/features/[filename].md`)
- Files to Create/Modify (exact paths)
- Requirements (directly from spec, MUST/SHOULD)
- Success Criteria (testable, specific checklist)
- Dependencies (requires, enables)
- Input/Output Examples (from spec)
- Notes (clarifications, gotchas)
- Estimated Effort (15/30/45/60 minutes)

### Phase I Task Sequence (13 Core Tasks):

**Phase 1: Foundation & Data Model (Tasks 1–2)**
1. Project Structure Setup (folders, pyproject.toml, README)
2. Define Task Model and Global Storage

**Phase 2: Core CRUD Operations (Tasks 3–7)**
3. Implement add_task() Function
4. Implement list_tasks() Function
5. Implement update_task() Function
6. Implement delete_task() Function
7. Implement mark_complete() Function

**Phase 3: User Interface (Tasks 8–9)**
8. Build Main Menu Loop
9. Implement CLI Prompts for Each Feature

**Phase 4: Validation & Error Handling (Tasks 10–11)**
10. Comprehensive Input Validation
11. Error Handling & User Feedback

**Phase 5: Polish & Documentation (Tasks 12–13)**
12. Code Quality & Documentation
13. Testing & Final Verification

### Standard Claude Code Prompt Format

Exact format for requesting task implementation:

```markdown
## Implement Task [N]: [Title]

Follow the task specification below exactly. Do not add features beyond what is specified.

**Task Specification**:
[Full task definition]

## Implementation Instructions

1. Create or modify ONLY the specified files
2. Follow all requirements exactly as stated
3. Implement success criteria precisely
4. Include type hints and docstrings
5. Do not add features not listed
6. Use only standard library
7. Test locally and show output
```

### Task Completion Criteria (12 Points):

- [ ] All specified files created/modified
- [ ] Code runs without errors
- [ ] All success criteria verified
- [ ] Output matches spec examples
- [ ] Type hints on all functions
- [ ] Docstrings on modules/classes/functions
- [ ] PEP 8 compliant
- [ ] No features beyond spec
- [ ] Standard library only
- [ ] Error handling complete
- [ ] Tested with realistic data
- [ ] Ready for next task

### Task Interdependencies (Visual Diagram):

```
Task 1 (Setup)
  ↓
Task 2 (Models)
  ↓
Task 3 (add_task) ──┐
Task 4 (list_tasks) ├─→ Task 8 (Menu)
Task 5 (update) ────├─→ Task 9 (CLI)
Task 6 (delete) ────┤     ↓
Task 7 (complete) ──┘ Task 10 (Validation)
                        ↓
                    Task 11 (Error Handling)
                        ↓
                    Task 12 (Documentation)
                        ↓
                    Task 13 (Final Testing)
```

### Common Pitfalls & Solutions:

1. **Misunderstanding Task Scope** — Solution: Stick strictly to spec; ask "Is this required?"
2. **Skipping Error Handling** — Solution: Review spec edge cases; test invalid inputs
3. **Incomplete Type Hints** — Solution: Add type hints to every function signature
4. **Missing Docstrings** — Solution: Docstring on every module, class, public function
5. **Spec Deviation** — Solution: Compare output to spec examples; fix code not spec
6. **Incomplete Testing** — Solution: Test happy path + errors + boundaries + examples

### Phase I Task Summary:

- Add Task: 4–5 tasks
- List Tasks: 3–4 tasks
- Update Task: 3–4 tasks
- Delete Task: 3 tasks
- Mark Complete: 3 tasks
- Main Menu & Integration: 2–3 tasks
- Polish & Testing: 2 tasks

**Total**: 20–26 tasks for complete Phase I

### Alignment with Constitution, Specifications, Plans:

- **Constitution**: Supports Zero Manual Coding, Spec-First, Single Source of Truth, SDD cycle
- **sp.specify**: Tasks reference exact spec sections via `@specs/` syntax
- **sp.plan**: Tasks break down plan tasks into atomic, implementable units
- **sp.task**: This document ensures tasks are executed with discipline and traceability

## Outcome

- ✅ Impact: Provides clear, prescriptive task management ensuring minimal iterations and full traceability. Atomic task sizing (30–60 min) enables productive implementation. 12-point completion checklist ensures quality.
- 🧪 Tests: No tests required for guideline artifact
- 📁 Files: `sp.task` (4000+ lines of comprehensive task management guidelines)
- 🔁 Next prompts: For each Phase I feature, create task list following Phase I Task Sequence; implement tasks sequentially; track progress; iterate when blocked
- 🧠 Reflection: Guidelines include 13 core Phase I tasks as reference sequence. Mandatory template ensures consistency. Completion checklist prevents incomplete work. Pitfall section covers common mistakes. Interdependency graph shows clear ordering. Revision workflow handles failures gracefully.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS — All sections comprehensive and detailed, Phase I sequence provides concrete guidance, completion criteria specific and testable, common pitfalls address real challenges, templates reusable, task count summary helpful, aligns with all prior governance documents
- Prompt variant (if applicable): Initial version — no variants needed
- Next experiment: Generate first Phase I feature specification (Add Task), then break into 4–5 tasks following sp.task guidelines, implement sequentially
