---
name: cicd
description: Builds and reviews CI/CD pipelines with fast feedback loops, caching, artifact promotion, and automated lint, test, and security gates.
---

# CI/CD Skill

## Purpose
Design reliable, repeatable build, test, security-scan, and deployment pipelines across CI/CD systems.

## Inputs Expected
- Application stack, build/test commands, and target environments
- Desired quality gates (linting, unit/integration tests, container/SAST scans, approvals)

## Workflow
1. Structure stages so fast checks (lint, unit tests, static checks) run before heavier builds and deployments.
2. Configure dependency caching, pinned tool/runner versions, and least-privilege deployment credentials.
3. Define rollback, environment promotion, and secret-handling rules.

## Output Format
- **Pipeline Design:** Stages, triggers, and caching strategy
- **Pipeline Configuration:** Ready-to-use workflow/config file
- **Gate & Rollout Notes:** Failure handling and environment protections

## Guardrails
- Never hardcode secrets or long-lived broad credentials in pipeline definitions.
- Pin action/image versions or digests where possible to avoid supply-chain drift.
