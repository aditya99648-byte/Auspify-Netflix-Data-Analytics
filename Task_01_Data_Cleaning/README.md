# Task 1 — Netflix Data Cleaning & Preparation
## Objective
Prepare the raw Netflix catalogue for reproducible analytics and reporting.
## Workflow
1. Load the original CSV, trim strings and audit nulls / duplicates.
2. Remove exact rows and duplicate show IDs if present (none found in the supplied data).
3. Repair misplaced movie durations (66, 74, 84 min) using the original values. Their ratings become Unknown.
4. Normalize content type, rating case and multi-country delimiters; seven country strings were cleaned.
5. Preserve missing categorical metadata as Unknown; parse addition dates and retain ten missing dates.
6. Derive year/month added, primary genre, numeric duration and duration unit; validate unique IDs, ratings and format-specific units.
7. Export cleaned CSV and an audit trail.

## Findings
8,807 rows retained, 12 original + 5 derived columns. Raw nulls: 4,307 cells (director 2,634; country 831; cast 825; date added 10; rating 4; duration 3). All 3 missing durations recovered. 7 ratings remain unknown. Ten genuine addition dates remain missing; corresponding derived dates are also blank. Unknown labels do not imply real data recovery.

## Run & evidence
Run `python Task_01_Data_Cleaning/analysis.py` from project root. See `outputs/netflix_cleaned.csv`, `data_quality_audit.csv`, `rating_duration_repairs.csv`, `cleaning_summary.json`, charts and evidence.
