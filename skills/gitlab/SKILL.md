---
name: gitlab
description: Creates GitLab CI/CD (.gitlab-ci.yml) pipelines, merge request review templates, and GitLab repository/issue workflows.
---

# GitLab Skill

## Purpose
Tailor CI/CD pipelines, merge request checklists, and repository automation specifically to GitLab conventions.

## Inputs Expected
- Project language/stack, GitLab runner tags/environments, or MR/issue workflow goal
- Branching model or release requirements

## Workflow
1. Define GitLab `stages`, `rules` (for merge requests vs. default branch), `cache`, and `artifacts`.
2. Structure jobs for clarity, repeatability, and fast failure on invalid changes.
3. Provide clear MR review checklists or issue/workflow templates when requested.

## Output Format
- **GitLab Workflow Overview:** Stages, rules, and runner assumptions
- **Configuration / Template:** Valid `.gitlab-ci.yml` or Markdown template
- **Usage Notes:** Required CI/CD variables or protected branch settings

## Guardrails
- Use modern `rules:` rather than legacy `only:`/`except:` syntax.
- Reference GitLab CI/CD variables rather than embedding secrets.
