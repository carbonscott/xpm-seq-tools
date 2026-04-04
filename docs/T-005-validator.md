# T-005: Validator CLI Handoff

**Date:** 2026-04-03
**File:** `xpm_seq/cli/validate.py`

---

## What It Does

The validator CLI (`xpm-validate`) loads a `.py` sequence script, simulates it
headlessly using the simulator from T-002, and reports measured event code rates.
This is the verification step in the LLM workflow: after generating a script with
`xpm-generate`, the LLM runs `xpm-validate` to confirm the rates match the user's
request before providing the deployment command.

## How It Works

### 1. Script Loading

Uses `simulator.load_script(path)` which:
- Reads the `.py` script source
- Replaces `from psdaq.seq.seq import *` with `from xpm_seq.seq import *` so it
  can run locally without the full psdaq installation
- Scripts already using `from xpm_seq.seq import *` work without modification
- Executes the script via `exec(compile(...))` to extract `instrset` and `seqcodes`

### 2. Macro Expansion (preproc)

Calls `preproc(instrset)` from `seq.py` to expand `Wait` and `WaitA` macros into
concrete instruction sequences. This is critical because:
- `Wait(n)` expands to nested conditional branches when `n > 4095` (maxocc)
- The expanded instruction count is what matters for the 2048 limit
- The simulator needs concrete instructions, not macros

### 3. Counter Conflict Validation

Checks for conditional counter conflicts using the same logic as `seq.py`'s
`validate()` function. The XPM has 4 conditional counters (CC 0-3), and nested
loops using the same counter create conflicts. The validator:
- Scans all conditional `Branch` instructions
- Records `[target_addr, source_line]` pairs per counter
- Checks that no loop range overlaps another on the same counter

### 4. Headless Simulation

Uses `HeadlessSimulator.simulate(expanded, start_frame, stop_frame)` to iterate
through the instruction set and collect event code firing times. The time window
(in seconds) is converted to frame numbers: `frame = seconds * TPGSEC / 0.98`.

### 5. Rate Calculation

For each event code bit that fired:
- `count` = number of times the bit was asserted
- `rate_hz` = count / simulation_duration_seconds
- `event_code` = 256 + engine * 4 + bit (maps bit to actual XPM event code)

## CLI Interface

```
xpm-validate script.py [--time START STOP] [--engine N] [--json]
```

| Flag | Default | Description |
|------|---------|-------------|
| `script.py` | (required) | Path to sequence script |
| `--time` | `0 0.98` | Simulation window in seconds |
| `--engine` | `0` | Engine number (0-7) for event code offset |
| `--json` | off | Output JSON instead of human-readable table |

### Human-readable output

```
Script: 33k_35k.py
Instructions: 53 / 2048
Simulation: 0s - 0.98s (0.98s)

 Bit  EvtCode     Count     Rate (Hz)  Description
 ---  -------     -----     ---------  -----------
   0      256     32500      33163.27  33kHz
   1      257     35000      35714.29  35kHz

Valid: YES
```

### JSON output schema

```json
{
  "script": "33k_35k.py",
  "instruction_count": 53,
  "instruction_limit": 2048,
  "simulation_time_sec": 0.98,
  "event_codes": {
    "0": {"count": 32500, "rate_hz": 33163.27, "description": "33kHz", "event_code": 256},
    "1": {"count": 35000, "rate_hz": 35714.29, "description": "35kHz", "event_code": 257}
  },
  "warnings": [],
  "valid": true
}
```

## Event Code Mapping

Each engine controls 4 event code bits. The `--engine` flag determines the offset:

| Engine | Event Codes |
|--------|-------------|
| 0 | 256-259 |
| 1 | 260-263 |
| ... | ... |
| 7 | 284-287 |

Formula: `event_code = 256 + engine * 4 + bit`

## Key Design Decisions

- **Counter validation is separate from `seq.validate()`**: The original `validate()`
  function loads scripts itself with psdaq imports. We re-implemented just the counter
  overlap check to work with already-loaded instruction sets.
- **Import replacement happens in `load_script()`**: This is shared code in
  `simulator.py` (T-002), not duplicated in the validator.
- **Warnings don't prevent output**: Even if instruction count exceeds 2048 or
  counters conflict, the simulation still runs and results are shown. The `valid`
  flag reflects whether any warnings exist.
