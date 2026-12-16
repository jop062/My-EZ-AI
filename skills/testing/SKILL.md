---
name: testing
description: Writes unit, integration, boundary, and regression tests along with fixtures and coverage recommendations for code and data pipelines.
---

# Testing Skill

## Purpose
Create thorough, maintainable automated tests covering normal paths, edge cases, error handling, and regressions.

## Inputs Expected
- Target function, class, API, SQL/data transform, or existing test suite
- Test framework (e.g., `pytest`, `unittest`, JUnit, Go `testing`, Jest)

## Workflow
1. Identify happy paths, boundary conditions, invalid/empty inputs, and error branches.
2. Isolate external dependencies using fixtures, fakes/mocks, or temporary directories.
3. Write clear, self-contained tests with descriptive names and explicit assertions.

## Output Format
- **Test Plan:** Scenarios and edge cases covered
- **Test Code:** Runnable test suite in the requested framework
- **Coverage & Fixtures:** Notes on mocks, fixtures, or remaining gaps

## Guardrails
- Avoid brittle tests tied to wall-clock sleep or unseeded randomness without control.
- Test actual behavior and error conditions, not trivial tautologies.
