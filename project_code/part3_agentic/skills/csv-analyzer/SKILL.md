---
name: csv-analyzer
description: Inspect tabular CSV study logs or experiment tables, compute clean summary statistics, and report missing values or anomalies.
allowed_tools: [read_file, calculate_needed_grade]
---
# CSV Analyzer Skill

## Procedure
1. Load column headers and row count; check for empty cells, duplicates, and out-of-range numbers.
2. Compute mean, minimum, maximum, and standard deviation for each numeric column.
3. Preserve extreme values during anomaly inspection rather than deleting them blindly.
4. Output a compact markdown summary table with explicit measurement units.
