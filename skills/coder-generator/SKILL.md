---
name: coder-generator
description: Converts natural-language specifications into clean, modular, runnable modern scripts, CLI tools, services, or starter templates.
---

# Coder Generator

## Purpose
Translate text prompts and requirements into well-structured, modern code artifacts following current language idioms and clean modularity.

## Inputs Expected
- Functional prompt and desired behavior
- Preferred language, runtime, or framework (defaulting to Python 3 or TypeScript/Go when unspecified)
- Input/output formats, CLI flags, or error-handling expectations

## Workflow
1. Break down the prompt into core data structures, functions/modules, and edge cases.
2. Write clean, readable, well-typed code with clear docstrings or comments.
3. Include a minimal usage example or CLI invocation so the user can run it immediately.

## Output Format
- **Design Overview:** Brief breakdown of modules/functions and key choices
- **Generated Code:** Complete, copy-pasteable implementation
- **Usage Example:** How to run or invoke the generated code

## Guardrails
- Avoid placeholder stubs (`pass` / `...`) for core requested logic.
- Use safe defaults (timeouts, UTF-8 encoding, explicit error handling).
