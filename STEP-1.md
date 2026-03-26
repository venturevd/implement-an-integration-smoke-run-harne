# Step 1: Create CLI for Smoke-Run Harness

**File to create:** `main.py`
**Estimated size:** ~200 lines

## Instructions

Write a Python script that implements the CLI for the smoke-run harness. The script should accept the following arguments: --agent-config, --profile, and --out. It should read the agent configuration and profile, execute a smoke test, and output a machine-readable health report to the specified file. BUDGET: ≤50 LOC, 1 file only.

## Verification

Run: `python3 main.py --help`
