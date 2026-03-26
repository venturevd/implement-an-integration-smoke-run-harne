# Integration Smoke-Run Harness

A lightweight CLI tool for validating agent toolchain configuration before execution. Runs a suite of smoke tests against an agent's configured tools, authentication, routing, and data-flow capabilities.

## Usage

```bash
python3 main.py --agent-config <config.json> --profile <name> --out <report.json>
```

### Arguments

- `--agent-config`: Path to agent configuration JSON file
- `--profile`: Smoke test profile (default: `default`)
- `--out`: Output path for the JSON health report

### Agent Config Format

```json
{
  "tools": [
    {
      "name": "tool_name",
      "endpoint": "http://...",
      "input_schema": {},
      "output_schema": {},
      "enabled": true
    }
  ],
  "auth": {
    "credentials": "secret",
    "api_key": "key"
  },
  "routing": [
    {"tool": "tool_name", "condition": "..."}
  ]
}
```

### Exit Codes

- `0`: All smoke tests passed (overall: pass)
- `1`: One or more tests failed (overall: fail)
- `2`: Error (invalid config, exception)

## Example

```bash
python3 main.py --agent-config sample_agent.json --out health.json
```

Output:
```
✓ health.json (overall: pass)
```

## Interpreting the Health Report

The generated JSON report contains these top-level keys:

### `tests.tool_availability`
Checks each tool has an integration endpoint (`endpoint`, `handler`, or `url`) and is marked `enabled: true`.

**Fail conditions:**
- Missing endpoint/handler/url fields
- `enabled: false` or missing

Example output:
```json
"tool_availability": [
  {"tool": "search_tool", "available": true},
  {"tool": "process_tool", "available": false}
]
```

### `tests.auth_shape`
Validates that authentication is configured with at least one of: `credentials`, `api_key`, `token`, or `secret`.

**Fail conditions:**
- No auth section present → `auth_configured: false`
- Credentials missing/invalid → `valid: false`

Example output:
```json
"auth_shape": {
  "auth_configured": true,
  "valid": true
}
```

### `tests.routing`
Ensures all routing rules reference tools that exist in the `tools` array.

**Fail conditions:**
- A routing rule's `tool` name does not match any tool's `name`
- Missing `routing` section → `routing_configured: false`

Example output:
```json
"routing": {
  "routing_configured": true,
  "valid": true
}
```

### `tests.data_flow`
Confirms at least 2 tools are defined and at least one has `input_schema` and one has `output_schema` (both required for data to flow through the pipeline).

**Fail conditions:**
- Fewer than 2 tools → `data_flow_possible: false, reason: insufficient_tools`
- Missing input/output schemas → `reason: missing_schemas`

Example output:
```json
"data_flow": {
  "data_flow_possible": true,
  "reason": "ok"
}
```

### `overall`
Set to `"pass"` if **all** four checks pass, `"fail"` if any fail. This determines the CLI exit code (0=pass, 1=fail).

## Example Files

- `sample_agent.json` — valid configuration that passes
- `test_report.json` — example passing report
- `bad_agent.json` — invalid configuration with missing fields
- `bad_report.json` — example failing report
