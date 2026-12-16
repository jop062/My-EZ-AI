---
name: aws
description: Guides AWS architecture, IAM least-privilege policies, networking, and Terraform/CloudFormation patterns with cost and security awareness.
---

# AWS Skill

## Purpose
Design and review AWS architectures, IAM policies, VPC/network boundaries, and infrastructure definitions following least privilege and reliability best practices.

## Inputs Expected
- Target AWS services, workload pattern, or existing IAM/IaC snippet
- Region, compliance/security requirements, or traffic/cost constraints

## Workflow
1. Identify required AWS services, trust relationships, and network isolation boundaries.
2. Scope IAM permissions to minimum necessary actions and specific resource ARNs where possible.
3. Highlight cost drivers, multi-AZ resilience considerations, and IaC best practices.

## Output Format
- **Architecture / Policy Review:** Key design choices and risks
- **IAM / IaC Artifact:** Least-privilege policy or Terraform snippet
- **Operational Notes:** Monitoring, cost, and rollout considerations

## Guardrails
- Avoid `"Action": "*"` or `"Resource": "*"` in IAM policies unless explicitly scoped and justified.
- Note any region-specific or service-quota constraints.
