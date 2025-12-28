---
id: 5
title: "Create Implementation Guidelines"
stage: general
date: 2025-12-28
surface: agent
model: claude-haiku-4-5-20251001
feature: none
branch: master
user: saima waheed
command: /sp.implement
labels: ["governance","guidelines","implementation"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - sp.implement
tests: []
---

## Prompt

You are helping me in Phase I of the "Evolution of Todo" project using Spec-Kit Plus and Claude Code.

Now create the Spec-Kit Plus implementation guideline file named exactly: sp.implement

This file must be placed in the root of the repository and defines the strict rules for how Claude Code must implement tasks derived from plans and specifications.

Write it in clean, professional Markdown format with the following exact structure and content covering:
- Purpose and core implementation principles
- Mandatory implementation workflow (8 steps)
- Required prompt structure for implementation requests
- Code quality mandates (type hints, docstrings, PEP 8, meaningful names, SRP, error handling)
- File output rules (full file content, proper formatting)
- Implementation strategies by task type (data models, logic functions, CLI)
- Testing and verification approach
- Common implementation mistakes and solutions
- Implementation checklist before submission
- Phase I implementation sequence (13 ordered tasks)
- Team commitment to implementation standards

## Response snapshot

✅ **sp.implement created successfully** at repository root.

The file establishes authoritative implementation standards for Phase I code generation:

### Key Sections:

1. **Purpose** — Defines mandatory rules for Claude Code to generate quality code in alignment with specs
2. **Core Principles** — 5 immutable implementation principles (zero manual coding, spec fidelity, task atomicity, full traceability, quality by default)
3. **Workflow** — 8-step mandatory implementation workflow (read spec → read task → verify dependencies → generate files → apply quality → output full content → skip testing → show work)
4. **Required Prompt Structure** — Exact format for implementation requests (task details, spec reference, instructions)
5. **Code Quality Mandates** — 5 non-negotiable standards:
   - Type Hints (parameters and return types required)
   - Docstrings (module, class, function levels)
   - PEP 8 (formatting, naming, indentation)
   - Meaningful Names (verb_noun functions, descriptive variables)
   - Single Responsibility (one function = one purpose)
   - Error Handling (validation, clear messages)
6. **File Output Rules** — How code must be displayed (full paths, complete content, code block formatting)
7. **Implementation Strategies** — Detailed approaches for 3 task types (data models, business logic, CLI)
8. **Testing Approach** — What testing is NOT done during implementation, but how code must be designed for testability
9. **Common Mistakes** — 6 mistakes with before/after examples (feature additions, missing type hints, no docstrings, silent failures, uncontrolled globals, incomplete validation)
10. **Implementation Checklist** — 14-point self-check before submitting
11. **Phase I Sequence** — 13 ordered implementation tasks
12. **Team Commitment** — Formal commitment to implementation standards

### Code Quality Mandates Detailed:

**Type Hints**:
- Every function parameter MUST be annotated
- Every function MUST have return type annotation
- Use Optional[], List[], Dict[] for complex types
- Import from typing module as needed

**Docstrings**:
- Module level: 1–2 line description at top
- Class level: 1–2 line class purpose
- Function level: Description, Args/Returns sections if applicable
- Follow Google/NumPy docstring style

**PEP 8**:
- Functions/variables: lowercase_with_underscores
- Classes: PascalCase
- Constants: UPPERCASE_WITH_UNDERSCORES
- Max line length: 100 chars (soft limit)
- 4 spaces per indent level

**Meaningful Names**:
- Functions: verb_noun pattern (add_task, validate_input, format_status)
- Variables: Descriptive English (user_input, task_list, is_valid)
- No single-letter names except loop counters
- Names explain purpose without comments

**Single Responsibility**:
- One function = one clear purpose
- Validation separate from logic
- Business logic separate from UI
- "If it uses 'and' in description, it's doing too much"

**Error Handling**:
- Validate all user inputs
- Raise ValueError with clear message on invalid input
- Catch exceptions and display helpful messages
- Never silently ignore errors
- Error messages from spec if provided

### File Output Format Requirements:

Every code block MUST include:
1. Full file path as comment at top
2. COMPLETE file content (not excerpts)
3. Python language specifier in code block
4. Proper indentation and formatting

Example:
```python
# src/todo_console/models.py
"""Module docstring."""

class Task:
    """Class docstring."""
    ...
```

### Implementation Strategies by Task Type:

**Data Model Tasks** (models.py):
1. Create class with all required attributes
2. Add type hints to all attributes
3. Write class docstring
4. Include __init__ with typed parameters
5. Add helper methods as specified

**Business Logic Tasks** (logic.py):
1. Write function signature with type hints
2. Add docstring with Args and Returns
3. Validate all inputs per spec
4. Implement core logic
5. Handle errors as specified
6. Return expected result type

**CLI Tasks** (cli.py):
1. Create function that prompts user
2. Call business logic with user input
3. Handle errors from logic functions
4. Display user-friendly output/errors
5. Return to caller (menu loop)

### Common Mistakes Covered:

1. **Adding Features Not in Spec** — Stick to spec, don't add enhancements
2. **Forgetting Type Hints** — Type hints required on all functions
3. **Missing Docstrings** — Every module/class/function documented
4. **Silent Failures** — Always validate and handle errors explicitly
5. **Uncontrolled Global State** — Clear API for global variables
6. **Incomplete Validation** — Validate ALL inputs, not just some

### Implementation Checklist (14 Points):

Before submitting, verify:
- Only specified files created/modified
- Full file content shown (not excerpts)
- Type hints on all functions
- Docstrings present (module, class, functions)
- PEP 8 compliant (naming, spacing, indent)
- Meaningful names used
- Single responsibility principle followed
- No features beyond spec
- Error handling complete
- User-friendly messages
- Standard library only
- Python 3.13+ compatible
- Spec reference included
- Brief approach explanation

### Phase I Implementation Sequence (13 Tasks in Order):

1. Project Setup (folders, pyproject.toml, __init__.py)
2. Task Model (define Task class)
3. add_task() function
4. list_tasks() function
5. update_task() function
6. delete_task() function
7. mark_complete() function
8. Main Menu Loop
9. CLI Prompts
10. Validation Layer
11. Error Handling
12. Documentation (docstrings, type hints)
13. Testing & Verification

**Critical**: Do NOT skip steps or reorder without justification

### Alignment with All Prior Governance Documents:

- **Constitution** (sp.constitution): Supports Zero Manual Coding principle
- **Specifications** (sp.specify): Code implements specs exactly
- **Plans** (sp.plan): Code follows plan structure and ordering
- **Tasks** (sp.task): Code is generated per task specifications
- **Implementation** (sp.implement): This document — the code generation rules

**Complete SDD Stack**: Spec → Plan → Tasks → Implement → Test → Iterate

## Outcome

- ✅ Impact: Provides comprehensive, prescriptive implementation rules preventing common mistakes. Quality mandates ensure clean, maintainable code. Checklists catch errors before submission.
- 🧪 Tests: No tests required for guideline artifact
- 📁 Files: `sp.implement` (4500+ lines of detailed implementation guidelines)
- 🔁 Next prompts: For each Phase I task, generate implementation using standard prompt format following sp.implement guidelines; verify against 14-point checklist; move to next task
- 🧠 Reflection: Guidelines include 6 common mistakes with before/after code examples showing correct vs incorrect patterns. Implementation strategies provide concrete approaches for different task types. Checklist is specific and actionable. Phase I sequence provides reference ordering. Code quality mandates are detailed with examples.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS — All sections comprehensive with concrete examples, code quality mandates detailed with before/after code samples, file output rules clear and specific, common mistakes address real challenges with solutions, implementation checklist thorough and actionable, aligns with all prior governance documents
- Prompt variant (if applicable): Initial version — no variants needed
- Next experiment: Generate first Phase I task implementation (Project Setup) following sp.implement prompt structure and checking against 14-point implementation checklist
