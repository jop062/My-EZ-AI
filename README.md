# MY-EZ-AI

A modular skill repository for **Code**, **Data**, **Cyber**, and **DevOps/Tooling** workflows.

## Structure
- `SKILL.md` — Top-level skill router and conventions
- `scripts/run_evals.py` — Validates and executes `skills/*/evals/evals.json` suites
- `references/` — Shared standards and conventions
- `assets/` — Shared templates and fixtures
- `skills/<skill-name>/` — Self-contained skills with `SKILL.md` and `evals/evals.json`

## Running Evals
```bash
python3 scripts/run_evals.py


#### `MY-EZ-AI/SKILL.md`
```markdown
---
name: my-ez-ai
description: Master skill router for MY-EZ-AI covering code modernization/generation/hardening, data analysis/translation/visualization, cyber threat modeling/vulnerability auditing/incident triage, and AWS, CI/CD, GitLab, Jira, and testing workflows.
---

# MY-EZ-AI Master Router

Route tasks to the matching sub-skill under `skills/`:

## Code Skills
- `coder-analyzer`: Audit legacy or technical-debt code and plan or draft ports to modern targets such as Java, Python, Go, or Terraform.
- `coder-generator`: Turn feature specifications or prompts into clean, idiomatic modern scripts, modules, or starter projects.
- `coder-checker`: Detect security vulnerabilities, reliability bugs, and anti-patterns, then output hardened code and fixes.

## Data Skills
- `data-analyzer`: Inspect datasets, compute summary statistics, detect anomalies, and surface domain-relevant insights.
- `data-translator`: Convert raw data samples, requirements, or schemas into Data Flow Diagrams (DFDs), logical/physical models, and SQL DDL.
- `data-visualizer`: Design clear insight visualizations and diagram specifications (Mermaid, Matplotlib/Seaborn, Vega-Lite).

## Cyber Skills
- `cyber-threat-model`: Map assets, entry points, trust boundaries, data flows, and STRIDE/MITRE ATT&CK threats.
- `cyber-vuln-audit`: Audit dependencies, container/IaC configs, and code diffs for CVEs, secrets, and misconfigurations with patches.
- `cyber-incident-triage`: Analyze security or pipeline logs, reconstruct incident timelines, and draft containment and recovery steps.

## DevOps & Engineering Tooling Skills
- `aws`: AWS architecture, IAM least-privilege policies, and IaC conventions.
- `cicd`: Build, test, lint, and security-gate pipeline definitions and release workflows.
- `gitlab`: GitLab CI/CD configurations, merge request review checklists, and issue/repository workflows.
- `jira`: User stories, acceptance criteria, sprint breakdowns, and issue triage templates.
- `testing`: Unit, integration, and regression test suites, fixtures, and coverage targets.

## Shared Conventions
- Every skill must include a `SKILL.md` with clear **Purpose**, **Inputs**, **Workflow**, **Output Format**, and **Guardrails**.
- Every skill should include `evals/evals.json` with deterministic test cases validated by `scripts/run_evals.py`.
