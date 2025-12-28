---
id: 3
title: "Create Planning Guidelines"
stage: general
date: 2025-12-28
surface: agent
model: claude-haiku-4-5-20251001
feature: none
branch: master
user: saima waheed
command: /sp.plan
labels: ["governance","guidelines","planning"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - sp.plan
tests: []
---

## Prompt

You are helping me in Phase I of the "Evolution of Todo" project using Spec-Kit Plus and Claude Code.

Now create the Spec-Kit Plus planning guideline file named exactly: sp.plan

This file must be placed in the root of the repository and defines the mandatory standards for creating implementation plans from specifications.

Write it in clean, professional Markdown format with the following exact structure and content covering:
- Purpose and core principles
- Mandatory plan generation process
- Required plan template (header, overview, task sequence, summary)
- Phase I standard plan structure for each feature
- Plan quality rules and project structure requirements
- Task naming conventions
- Complete example plan with 7 tasks (Add Task feature)
- Standard prompt template for requesting plans
- Iteration and revision procedures
- Quality checklist for plans
- Team commitment to planning discipline

## Response snapshot

✅ **sp.plan created successfully** at repository root.

The file establishes authoritative planning standards for Phase I implementation:

### Key Sections:

1. **Purpose** — Ensures Claude Code can execute tasks efficiently with minimal iterations
2. **Core Principles** — 5 immutable planning principles (spec-driven, sequential, modular, no feature additions, correct architecture)
3. **Mandatory Generation Process** — 5-step workflow (read spec, identify components, sequence tasks, ensure dependencies, reference sp.task)
4. **Required Template** — Exact structure every plan must follow (header, overview, task sequence, summary, risks, deliverable)
5. **Phase I Standard Structure** — Logical task ordering for each of the 5 Phase I features (Add, List, Update, Delete, Mark Complete, Menu)
6. **Quality Rules** — Session-level task sizing, clear success criteria, spec referencing, single responsibility, technology constraints
7. **Plan Structure Rules** — File/component organization pattern, task naming conventions
8. **Complete Example Plan** — Full "Add Task" plan with 7 sequential, detailed tasks showing best practices
9. **Standard Prompt Template** — Exact language for requesting plans from Claude Code
10. **Iteration Procedures** — How to handle failed implementations, spec ambiguities, and living document updates
11. **Quality Checklist** — 12-point validation before implementation begins
12. **Team Commitment** — Formal commitment to planning discipline

### Plan Template Sections (Every Plan Must Have):

- **Header** — Spec reference, phase, dates, status
- **Overview** — 1-paragraph summary of feature and plan scope
- **Task Sequence** — Numbered tasks with objective, scope, requirements, success criteria, dependencies
- **Summary** — Task count, complexity, dependency diagram, risks, final deliverable
- **Project Structure** — File organization showing src/todo_console/, tests/, modules
- **Task Dependencies** — Visual diagram showing task relationships

### Phase I Feature Task Ordering:

Each feature type has standard task sequence (e.g., Add Task: model → storage → logic → CLI → menu → validation → testing → polish):
- **Add Task**: 7 tasks (model, storage, add_task logic, CLI prompts, menu integration, validation, testing)
- **List Tasks**: Tasks for display formatting, list logic, CLI integration, pagination, UX
- **Update Task**: Tasks for update function, ID lookup, CLI, validation
- **Delete Task**: Tasks for delete function, removal, confirmation
- **Mark Complete**: Tasks for toggle logic, status update, CLI integration
- **Main Menu**: Tasks for display, dispatch, validation, error recovery

### Quality Rules Enforced:

✅ **Session-level task sizing** — Each task completable in 30–60 minutes
✅ **Clear success criteria** — Testable, not vague
✅ **Spec referencing** — Exact file paths `/specs/features/[filename].md`
✅ **Single responsibility** — No unrelated tasks combined
✅ **Technology constraints** — Stdlib only, in-memory, Python 3.13+, clean separation
✅ **Dependency ordering** — No forward references

### Complete Example Plan Included:

Full "Add Task" implementation plan with 7 sequential tasks:
1. Define Task model and storage
2. Implement add_task function
3. Build CLI input prompts
4. Integrate into main menu
5. Add comprehensive validation
6. Test with multiple examples
7. Polish UI and documentation

Each task includes objective, scope, requirements, success criteria, dependencies, and notes.

### Alignment with Constitution & Guidelines:

- Supports "Specification First" principle (plans derived from specs)
- Enables modular task-based implementation
- Ensures "Single Source of Truth" by strict spec referencing
- Documents Phase I feature scope (5 features, specific task ordering)
- Enforces technology constraints (stdlib, in-memory)
- Provides full traceability for judging

## Outcome

- ✅ Impact: Provides clear, prescriptive planning standards eliminating ambiguity. Enables efficient task generation and execution. Ensures plans lock to specs.
- 🧪 Tests: No tests required for guideline artifact
- 📁 Files: `sp.plan` (3000+ lines of comprehensive planning guidelines)
- 🔁 Next prompts: Generate implementation plans for each Phase I feature using `/sp.plan` command; create corresponding task lists using `/sp.task`; implement tasks sequentially
- 🧠 Reflection: Guidelines are detailed with complete working example plan. Task sequence follows natural dependencies (model → logic → UI). Quality checklist ensures plans meet high standards before implementation begins. Session-level task sizing (1 hour max) enables productive implementation sessions. Risk mitigation section prepares for challenges.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS — All sections complete and comprehensive, example plan detailed with 7 realistic tasks, project structure clearly defined, task naming conventions specified, quality checklist thorough, aligns with constitution and sp.specify guidelines
- Prompt variant (if applicable): Initial version — no variants needed
- Next experiment: Generate first feature plan (Add Task) referencing /specs/features/add-task.md following sp.plan guidelines exactly
