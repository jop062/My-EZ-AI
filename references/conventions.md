# Shared MY-EZ-AI Conventions

1. **Explicit Assumptions:** State any missing inputs, runtime versions, or domain assumptions clearly before generating final artifacts.
2. **Actionable Outputs:** Prefer concrete code, SQL DDL, Mermaid diagrams, or patches over abstract advice.
3. **Security & Least Privilege:** Never emit hardcoded secrets, overly permissive wildcards (`*`) without justification, or unsafe shell/SQL string concatenation.
4. **Eval Coverage:** Add at least two test cases to `evals/evals.json` whenever adding or modifying a skill workflow.
