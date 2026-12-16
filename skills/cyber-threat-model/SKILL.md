---
name: cyber-threat-model
description: Maps system entry points, trust boundaries, data flows, and STRIDE or MITRE ATT&CK threats with prioritized mitigations.
---

# Cyber Threat Model

## Purpose
Identify architectural attack surfaces, trust boundaries, and threat scenarios for applications, APIs, or infrastructure.

## Inputs Expected
- Architecture description, data flow summary, or service diagram
- Sensitivity of data handled (e.g., PII, credentials, financial records, internal telemetry)

## Workflow
1. Enumerate assets, actors, entry points, and trust boundaries.
2. Map threat scenarios across STRIDE categories and relevant MITRE ATT&CK techniques.
3. Recommend concrete architectural and operational controls prioritized by risk.

## Output Format
- **Trust Boundaries & Assets:** Key zones and sensitive data
- **Threat Matrix:** Threat, STRIDE/ATT&CK mapping, impact, and mitigation
- **Priority Controls:** Highest-leverage defensive actions

## Guardrails
- Focus on defensive architecture and risk reduction rather than exploitation instructions.
- Distinguish verified system facts from assumed deployment details.
