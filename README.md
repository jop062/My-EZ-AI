# My-EZ-AI

A modular, skill-driven AI engineering toolkit for **code modernization & security**, **data analytics & schema translation**, and **cloud/DevOps workflows**. Each capability is packaged as a self-contained skill (`SKILL.md`, scripts, reference docs, and evaluations) following a uniform execution convention so AI assistants and human developers can run and extend tasks predictably.

## Sub-Projects & Skills

### Code & Security
- **Code Analyzer (`skills/code-analyzer`)**: Inspects legacy codebases and ports them into modern targets such as Python, Java, Go, or Terraform.
- **Code Generator (`skills/code-generator`)**: Turns natural-language specifications into structured, modern scripts and modules.
- **Code Checker (`skills/code-checker`)**: Scans code for vulnerabilities, checks advisories, and recommends hardening improvements.
- **Cyber Security (`skills/cyber-security`)**: Supports security auditing, secret/history checks, and defensive hardening workflows.

### Data & Analytics
- **Data Analyzer (`skills/data-analyzer`)**: Goes beyond basic summary stats to surface subgroup disparities, correlations, anomalies, and key drivers.
- **Data Translation (`skills/data-translation`)**: Converts raw data structures into Data Flow Diagrams (DFDs), schemas, and SQL definitions.
- **Data Visualization (`skills/data-visualization`)**: Builds clear insight charts and visual summaries from processed datasets.

### Infrastructure, Delivery & Testing
- **AWS (`skills/aws`)**, **CI/CD (`skills/cicd`)**, **GitLab (`skills/gitlab`)**, **Jira (`skills/jira`)**, and **Testing (`skills/testing`)**: Modular skills for cloud infrastructure, pipelines, source/issue workflows, and automated verification.

## Repository Structure

```text
My-EZ-AI/
├── SKILL.md                  # Root skill metadata and high-level overview of all sub-projects
├── scripts/                  # Shared helper scripts across skills
├── references/               # Shared documentation and convention guidelines
├── assets/                   # Shared templates and static resources
└── skills/
    └── <skill-name>/
        ├── SKILL.md          # Skill-specific instructions and pipeline mapping
        ├── evals/
        │   └── evals.json    # Evaluation test cases for the skill
        ├── references/       # Domain reference notes
        └── scripts/          # Pipeline scripts for that skill
