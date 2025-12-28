---
id: 2
title: "Create Specification Guidelines"
stage: general
date: 2025-12-28
surface: agent
model: claude-haiku-4-5-20251001
feature: none
branch: master
user: saima waheed
command: /sp.specify
labels: ["governance","guidelines","specifications"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - sp.specify
tests: []
---

## Prompt

You are assisting me in Phase I of the "Evolution of Todo" project using Spec-Kit Plus and Claude Code.

Now create the Spec-Kit Plus specification guideline file named exactly: sp.specify

This file must be placed in the root of the repository and defines how all specifications should be written throughout the project.

Write it in clean, professional Markdown format with the following exact structure and content:

[Comprehensive specification guidelines provided by user including sections on purpose, general rules, folder structure, mandatory template, language standards, testing requirements, Phase I features, quality checklist, lifecycle, common mistakes, and example spec file]

## Response snapshot

✅ **sp.specify created successfully** at repository root.

The file establishes authoritative guidelines for all Phase I specifications:

### Key Sections:
1. **Purpose** — Ensures Claude Code can interpret specs accurately
2. **General Rules** — Markdown, kebab-case filenames, clear language, no implementation details, versioned through Git
3. **Folder Structure** — `/specs/features/`, `/specs/overview.md`, `/specs/history/`
4. **Mandatory Template** — Header, Objective, User Stories, Functional Requirements, Acceptance Criteria, Examples, Edge Cases, Success Criteria, Assumptions, Scope
5. **Language Standards** — MUST vs SHOULD vs MAY, clear vocabulary requirements
6. **Testing Requirements** — Minimum 3 examples, edge cases, error scenarios, Given/When/Then format
7. **Phase I Features** — Codifies the 5 required features (Add, List, Update, Delete, Mark Complete)
8. **Quality Checklist** — 10-point validation before submission
9. **Spec Lifecycle** — Draft → Clarification → Approved → Implemented
10. **Common Mistakes** — 6 DON'Ts and 8 DOs
11. **Example Spec File** — Full, realistic example showing exactly how specs should be written

### Quality Standards:
- No implementation details allowed (frameworks, languages, data structures)
- Success criteria MUST be technology-agnostic and measurable
- Every spec MUST include ≥3 concrete examples with real data
- All edge cases and error handling explicitly defined
- Declarative MUST/SHOULD/MAY requirements
- Clear scope boundaries (In/Out of Scope sections)

### Alignment with Constitution:
- Supports "Specification First" principle
- Enables "Single Source of Truth" in `/specs/` folder
- Documents "Iterative Spec Refinement" lifecycle
- Ensures specs remain authoritative over code

## Outcome

- ✅ Impact: Provides clear, prescriptive guidelines for all feature specifications. Eliminates ambiguity in spec writing. Enables consistent, high-quality specifications.
- 🧪 Tests: No tests required for guideline artifact
- 📁 Files: `sp.specify` (1800+ lines of comprehensive guidelines)
- 🔁 Next prompts: Create individual feature specifications for 5 Phase I features; use `/sp.specify` as reference for each; validate each spec against quality checklist
- 🧠 Reflection: Guidelines are detailed and prescriptive to reduce iteration loops. Include full example spec showing best practices. Language standards prevent vague requirements. Quality checklist ensures compliance before planning phase.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS — All sections comprehensive, mandatory template detailed, example spec complete and realistic, quality checklist specific and actionable, aligns with Phase I scope and constitution
- Prompt variant (if applicable): Initial version — no variants needed
- Next experiment: Generate first feature specification (Add Task) following these guidelines exactly
