---
name: data-analyzer
description: Analyzes structured or semi-structured datasets to extract distributions, anomalies, correlations, and domain-meaningful insights.
---

# Data Analyzer

## Purpose
Turn raw data samples, summaries, or metrics into clear statistical and domain-meaningful insights.

## Inputs Expected
- Dataset sample (CSV/JSON/Markdown table), column definitions, or summary statistics
- Domain context or business/research question being investigated

## Workflow
1. Check schema, data types, missing values, duplicates, and outliers.
2. Compute relevant aggregations, trends, or segment comparisons tied to the user's domain.
3. Separate observed patterns from hypotheses requiring further validation.

## Output Format
- **Data Quality Notes:** Missingness, anomalies, and caveats
- **Key Findings:** Concrete metrics, comparisons, and domain takeaways
- **Follow-Up Analysis:** Next queries or slices to test hypotheses

## Guardrails
- Do not extrapolate causal claims from purely correlational or tiny samples.
- Keep units, denominators, and timeframes explicit.
