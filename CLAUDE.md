# XPM Timing Sequence Tools

Single-file PEP 723 CLI for creating and validating XPM timing sequence scripts for LCLS-II.
No install needed — run directly with `uv run --script xpm-seq.py <subcommand>`.
Or make it executable: `chmod +x xpm-seq.py && ./xpm-seq.py <subcommand>`.

## Domain Constraints

- LCLS-II produces **910,000 beam buckets** in **0.98 seconds** (base rate ~928,571 Hz).
- All periodic rates must divide evenly into 910,000 to repeat exactly. There are exactly
  **100 exact sub-harmonic rates** (divisors of 910,000 = 2^4 × 5^4 × 7 × 13).
- Each XPM has **8 sequence engines** (0–7), each controlling **4 event codes**:
  engine 0 → codes 256–259, engine 1 → 260–263, …, engine 7 → 284–287.
- Instruction cache limit: **2048 instructions** per engine.
- Only **4 conditional counters** (0–3) per engine for loops.
- Sequences synchronize on the "1H" marker and repeat every 910,000 buckets.

## Tools

### ratecalc — Check rate feasibility

Convert Hz to bucket periods and enumerate exact sub-harmonic rates. Run this
first to verify requested rates are achievable.

```bash
# Look up rates
uv run --script xpm-seq.py ratecalc 33000 35000 --json

# Reverse lookup: period to Hz
uv run --script xpm-seq.py ratecalc --period 28 --json

# List all 100 exact sub-harmonic rates
uv run --script xpm-seq.py ratecalc --list --json
```

JSON output for rate lookup:
```json
{
  "rates": [
    {
      "requested_hz": 33000.0,
      "period": 28,
      "actual_rate_hz": 33163.27,
      "error_pct": 0.4947,
      "exact_subharmonic": true
    }
  ]
}
```

JSON output for `--list`:
```json
{
  "subharmonics": [
    {"period": 1, "rate_hz": 928571.43},
    {"period": 2, "rate_hz": 464285.71},
    ...
  ]
}
```

### generate — Produce sequence scripts

Generate `.py` sequence scripts compatible with `seqprogram.py` on S3DF.

**Periodic sequences** (most common):
```bash
# From Hz (auto-converts to periods)
uv run --script xpm-seq.py generate periodic --rates 33000 35000 \
  --descriptions "33kHz" "35kHz" -o 33k_35k.py --json

# From bucket periods directly
uv run --script xpm-seq.py generate periodic --periods 28 26 --start 0 0 \
  --descriptions "33kHz" "35kHz" -o 33k_35k.py --json
```

Options: `--rates HZ...` or `--periods INT...` (mutually exclusive),
`--start INT...` (bucket offsets, default all 0), `--descriptions STR...` (required),
`--repeat INT` (-1 = infinite, default), `--marker STR` (sync marker),
`--merge` (all triggers on one code), `--no-resync`, `-o FILE`, `--json`.

JSON summary (emitted to stderr):
```json
{
  "generator": "periodic",
  "instruction_count": 53,
  "periods": [28, 26],
  "lcm_period": 364,
  "actual_rates_hz": [33163.27, 35714.29],
  "descriptions": ["33kHz", "35kHz"],
  "output_file": "33k_35k.py"
}
```

**Train (burst) sequences**:
```bash
uv run --script xpm-seq.py generate train --train-spacing 910000 --bunch-spacing 1 \
  --bunches-per-train 100 --description "burst" -o burst.py --json
```

Options: `--train-spacing INT` (required), `--bunch-spacing INT` (required),
`--bunches-per-train INT` (required), `--start-bucket INT` (default 0),
`--charge INT` (pC), `--repeat INT` (0 = no repeat), `--notify`,
`--description STR` (required), `-o FILE`, `--json`.

### validate — Simulate and verify

Load a sequence script, simulate it headlessly, and report measured event
code rates. Use this to verify generated scripts before deployment.

```bash
# Human-readable output
uv run --script xpm-seq.py validate 33k_35k.py

# JSON output with custom engine number
uv run --script xpm-seq.py validate 33k_35k.py --engine 4 --json

# Custom simulation window
uv run --script xpm-seq.py validate 33k_35k.py --time 0 0.98 --json
```

Options: `script.py` (positional), `--time START STOP` (seconds, default 0 0.98),
`--engine INT` (for event code offset, default 0), `--json`.

JSON output:
```json
{
  "script": "33k_35k.py",
  "instruction_count": 53,
  "instruction_limit": 2048,
  "simulation_time_sec": 0.98,
  "event_codes": {
    "0": {
      "count": 32500,
      "rate_hz": 33163.27,
      "description": "33kHz",
      "event_code": 256
    },
    "1": {
      "count": 35000,
      "rate_hz": 35714.29,
      "description": "35kHz",
      "event_code": 257
    }
  },
  "warnings": [],
  "valid": true
}
```

Warnings include: instruction count exceeding 2048 limit, conditional counter
conflicts (overlapping loops on the same counter).

## Typical Workflow

When a user requests timing sequences, follow this workflow:

1. **Check feasibility** — Run `uv run --script xpm-seq.py ratecalc` to convert
   requested Hz to bucket periods and check if they are exact sub-harmonics. If
   the error percentage is significant, inform the user of the actual achievable rate.

2. **Generate script** — Run `uv run --script xpm-seq.py generate` with the
   appropriate generator type (periodic or train). Use `--json` to get the
   instruction count and verify it stays under 2048.

3. **Validate** — Run `uv run --script xpm-seq.py validate` on the generated script
   to simulate one full 0.98-second cycle and confirm event code counts and rates
   match expectations.

4. **Provide deployment command** — Give the user the `seqprogram.py` command:
   ```
   python seqprogram.py --seq ENGINE:SCRIPT.py --pv PV_NAME
   ```
   Example: `python seqprogram.py --seq 4:33k_35k.py --pv DAQ:NEH:XPM:2`

   The user needs to specify which XPM PV and engine number based on their
   hutch and experiment setup. Common PVs:
   - `DAQ:NEH:XPM:0` — SXR hutch
   - `DAQ:NEH:XPM:2` — NEH hutch

## Event Code Allocation

When choosing an engine, check which event codes are already in use. Engines 4–7
on the SXR XPM (DAQ:NEH:XPM:0) control laser triggers (codes 272–287). Don't
reassign engines without confirming with the user.

## Notes

- Generated scripts use `from psdaq.seq.seq import *` for S3DF compatibility
  (where `seqprogram.py` runs). The validator handles this automatically.
- The `--json` flag on `generate` emits the summary to **stderr**, not stdout
  (stdout contains the script itself or goes to the output file).
- For rates that aren't exact sub-harmonics, the generator uses the nearest
  integer period. Use `ratecalc` to show the user the actual rate and error
  percentage before generating.
