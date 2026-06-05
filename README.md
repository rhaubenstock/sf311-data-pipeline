# 311 Data Pipeline

End-to-end data pipeline for ingesting, cleaning, validating, and analyzing 311 service request data.

## Project Goal

This project transforms raw 311 service request data into cleaner analytical datasets that can support civic operations, service trend analysis, and AI-assisted issue classification.

## Current Status

Initial project scaffold. Core pipeline, schema definitions, quality checks, and tests are under development.

## Repository Structure

```text
data/
  raw/      # Raw source data; not committed
  clean/    # Cleaned intermediate data; not committed
  marts/    # Analysis-ready outputs; not committed

tests/
  test_pipeline.py
  test_quality_checks.py

pipeline.py         # Main pipeline entry point
quality_checks.py   # Data validation and quality checks
schema.py           # Expected columns, types, and schema rules
constants.py        # Shared constants and configuration values
utils.py            # Utility functions

DESIGN.md           # Design notes and architecture decisions
CHANGELOG.md        # Project change history
README.md           # Project overview
requirements.txt    # Python dependencies