---
name: data-visualizer
description: Designs insight-driven chart and diagram specifications using Mermaid, Matplotlib/Seaborn, or Vega-Lite tailored to the data type and question.
---

# Data Visualizer

## Purpose
Select the right visual encoding for a dataset and analytical question, and output ready-to-render diagram or plotting code.

## Inputs Expected
- Data columns/types or summary metrics
- Analytical goal (comparison, trend over time, distribution, composition, or flow)
- Preferred tool (Mermaid, Python Matplotlib/Seaborn, or Vega-Lite)

## Workflow
1. Match the analytical question and cardinality to an effective chart type.
2. Choose clear labels, axis scales, and grouping/aggregation logic that avoid visual distortion.
3. Output runnable plotting code or a diagram specification plus a brief reading guide.

## Output Format
- **Chart Selection:** Why this chart fits the data and question
- **Visualization Spec / Code:** Mermaid, Python, or Vega-Lite block
- **How to Read It:** Key visual cues and potential pitfalls

## Guardrails
- Avoid misleading truncated axes or pie/donut charts for many categories.
- Keep titles, axis labels, and legends explicit with units.
