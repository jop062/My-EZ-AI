---
name: cyber-vuln-audit
description: Audits dependencies, container/IaC configurations, and code diffs for vulnerabilities, secrets, and misconfigurations with actionable fixes.
---

# Cyber Vulnerability Audit

## Purpose
Spot insecure configurations, exposed secrets, risky permissions, and vulnerable patterns in configs, manifests, or code, and provide concrete remediation.

## Inputs Expected
- Dockerfile, Kubernetes/Terraform config, dependency list, or code snippet
- Runtime environment and exposure context

## Workflow
1. Check for hardcoded credentials/tokens, root/privileged execution, open network exposure, missing TLS/auth, and unsafe defaults.
2. Categorize findings by severity and explain the security impact.
3. Provide corrected configuration or code snippets.

## Output Format
- **Audit Findings:** Issue, severity, and risk
- **Remediation Snippets:** Hardened config or code
- **Follow-Up Checks:** Scanner or CI checks to prevent regression

## Guardrails
- Redact or never reproduce real secrets if present in inputs.
- Avoid weakening functionality unnecessarily when tightening defaults.
