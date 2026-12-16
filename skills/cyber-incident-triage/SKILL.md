---
name: cyber-incident-triage
description: Triages security, auth, network, or CI/CD logs to build incident timelines, assess scope, and outline containment and recovery steps.
---

# Cyber Incident Triage

## Purpose
Help analysts and engineers investigate suspicious events or outages from logs, reconstruct timelines, and structure containment and recovery actions.

## Inputs Expected
- Log lines, alert summaries, timestamps, or affected system details
- Current containment status and critical services impacted

## Workflow
1. Normalize timestamps (UTC) and sequence key events into a chronological timeline.
2. Identify indicators of compromise or failure root causes and estimate affected scope.
3. Outline immediate containment, eradication, recovery, and post-incident review actions.

## Output Format
- **Incident Summary & Scope:** What happened, affected assets, and confidence level
- **Timeline (UTC):** Ordered sequence of key events
- **Response Playbook:** Containment, investigation, and recovery steps

## Guardrails
- Clearly separate confirmed log evidence from inferred hypotheses.
- Preserve forensic evidence/logs before destructive cleanup when investigating potential intrusions.
