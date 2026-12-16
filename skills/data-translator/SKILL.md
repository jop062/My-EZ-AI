---
name: data-translator
description: Translates data requirements, sample records, or existing structures into Data Flow Diagrams (DFDs), relational/dimensional schemas, and SQL DDL.
---

# Data Translator

## Purpose
Convert raw data shapes and domain workflows into Data Flow Diagrams, logical/physical data models, and executable SQL schemas.

## Inputs Expected
- Sample records, entity descriptions, or existing table/JSON structures
- Target database dialect (e.g., PostgreSQL, MySQL, SQLite, Snowflake) or diagram format (Mermaid)

## Workflow
1. Identify entities, attributes, relationships, keys, and data movement stages.
2. Produce a clear Data Flow Diagram (Mermaid) showing sources, transforms, stores, and sinks.
3. Generate normalized or dimensional schema definitions and SQL DDL with constraints and indexes.

## Output Format
- **Data Flow Diagram:** Mermaid flowchart/DFD
- **Schema Design:** Entities, keys, and relationships
- **SQL DDL:** Ready-to-run table definitions with primary/foreign keys and constraints

## Guardrails
- Enforce appropriate data types, `NOT NULL` constraints, and referential integrity.
- Call out normalization trade-offs (e.g., 3NF vs. denormalized reporting tables).
