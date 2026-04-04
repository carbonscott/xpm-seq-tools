# Architecture Decisions

**Date:** 2026-04-03
**Status:** Supersedes HANDOFF.md Sections 7 (Proposed Architecture) and 10 (Milestones)

Read **HANDOFF.md** first for domain context (timing system, instruction set, 910k buckets,
event codes). This document covers *what we're building and how*.

---

## 1. What We're Building

Three standalone CLI tools that an LLM (Claude Code, opencode, etc.) can invoke during
conversation to help users create and validate XPM timing sequence scripts:

| Tool | Purpose |
|------|---------|
| `xpm-ratecalc` | Convert Hz to bucket periods, show achievable rates, check feasibility |
| `xpm-generate` | Produce `.py` sequence scripts via PeriodicGenerator / TrainGenerator |
| `xpm-validate` | Simulate a script headlessly, report measured event code rates |

The LLM **is** the natural language interface. There is no separate "Phase 2" NL front-end
to build. The LLM reads user requests, calls these tools via bash, interprets the output,
and collaborates with the user on the result.

### Typical LLM Workflow

```
User: "I need 33 kHz and 35 kHz triggers"

LLM:  $ xpm-ratecalc 33000 35000 --json        # 1. check feasibility
      → period=28 (actual 33163 Hz, 0.5% error), period=26 (actual 35714 Hz, 2% error)

LLM:  $ xpm-generate periodic --rates 33000 35000 \
        --descriptions "33kHz" "35kHz" -o 33k_35k.py   # 2. generate script

LLM:  $ xpm-validate 33k_35k.py --json          # 3. verify rates match
      → code 0: 33163 Hz, code 1: 35714 Hz, 53 instructions, PASS

LLM:  "Here's your script. To deploy:
       python seqprogram.py --seq 4:33k_35k.py --pv DAQ:NEH:XPM:2"
```

---

## 2. Key Decision: No psana Dependency

The entire stack must run locally with only `numpy` as an external dependency.
We achieve this by **vendoring** 5 small files from the lcls2 repo and writing 2 new modules.

The heavy dependencies (`seqprogram.py` → EPICS PVA, `seqplot.py` → PyQt5) are NOT vendored.
We extract only the simulation logic from `seqplot.py`.

---

## 3. Package Structure

```
xpm_seq/                          # Python package
  __init__.py
  tsdef.py                        # Vendored: timing definitions (LCLS-II hardcoded)
  seq.py                          # Vendored: instruction classes + preproc + validate
  globals.py                      # Vendored: constants (TPGSEC=910000, etc.)
  periodicgenerator.py            # Vendored: PeriodicGenerator class
  traingenerator.py               # Vendored: TrainGenerator class
  simulator.py                    # NEW: headless Engine + simulation loop
  rates.py                        # NEW: rate math (Hz ↔ periods, sub-harmonics)
  cli/
    __init__.py
    generate.py                   # CLI entry point: xpm-generate
    validate.py                   # CLI entry point: xpm-validate
    ratecalc.py                   # CLI entry point: xpm-ratecalc
tests/
  golden/                         # Example scripts from lcls2 repo as test fixtures
  test_rates.py
  test_generator.py
  test_simulator.py
  test_roundtrip.py
pyproject.toml                    # Package config with CLI entry points
```

---

## 4. Vendoring Plan (File-by-File)

Source repo: `/sdf/data/lcls/ds/prj/prjcwang31/results/timing-sequence/lcls2/psdaq/psdaq/`

### 4.1 `configdb/tsdef.py` → `xpm_seq/tsdef.py`

**What it does:** Defines marker names, rates, and intervals for both UED and LCLS-II modes.
Switches mode based on `socket.gethostname()`.

**Changes needed:**
- Remove `import socket` and the `if 'ued' in socket.gethostname()` branch
- Hardcode the LCLS-II definitions (the `else` block) as the default
- Add `os.environ.get('XPM_SEQ_MODE')` check so UED mode can be activated via env var
- All variable names must stay identical (`fixedRates`, `FixedIntvsDict`, `ACIntvsDict`, etc.)
  because `seq.py` does `from ... tsdef import *`

**Key data (LCLS-II mode):**
```python
FixedIntvsDict = {
    "1H":    {"intv": 910000, "marker": 0},
    "10H":   {"intv": 91000,  "marker": 1},
    "100H":  {"intv": 9100,   "marker": 2},
    "1kH":   {"intv": 910,    "marker": 3},
    "10kH":  {"intv": 91,     "marker": 4},
    "70kH":  {"intv": 13,     "marker": 5},
    "910kH": {"intv": 1,      "marker": 6},
}
```

### 4.2 `seq/seq.py` → `xpm_seq/seq.py`

**What it does:** Core instruction set — every instruction class (`FixedRateSync`, `ACRateSync`,
`Branch`, `ControlRequest`, `CheckPoint`, `BeamRequest`, `Call`, `Return`) plus macro classes
(`Wait`, `WaitA`) and utility functions (`preproc`, `validate`, `relocate`).

Each instruction has an `execute(engine)` method used by the simulator.

**Changes needed:**
- Line 1: `from psdaq.configdb.tsdef import *` → `from .tsdef import *`
- Everything else stays byte-for-byte identical

### 4.3 `seq/globals.py` → `xpm_seq/globals.py`

**What it does:** Constants: `TPGSEC = 910000`, `MAXSEQ = 64`, `MAXDST = 16`, etc.

**Changes needed:** None. Copy as-is.

### 4.4 `seq/periodicgenerator.py` → `xpm_seq/periodicgenerator.py`

**What it does:** `PeriodicGenerator` class that takes period/start lists and generates
interleaved periodic patterns. Outputs Python source code as a list of strings (`self.instr`).

**Changes needed:**
- `import psdaq.configdb.tsdef as ts` → `from . import tsdef as ts`
- Any other `psdaq` imports → relative imports

**Key behavior:** `self.instr` is a list of strings like
`'instrset.append( ControlRequest([0, 1]) )'`. The `main()` function prints these.
The CLI wrapper captures `self.instr` and writes to a file.

### 4.5 `seq/traingenerator.py` → `xpm_seq/traingenerator.py`

**What it does:** `TrainGenerator` class for pulse train patterns. Same output pattern
as PeriodicGenerator.

**Changes needed:**
- `from .globals import *` — already uses relative import pattern, just verify
- Fix any remaining `psdaq` absolute imports

### 4.6 NOT vendored

- `seqprogram.py` — requires EPICS PVA (hardware communication, S3DF only)
- `seqplot.py` — requires PyQt5 (we extract `Engine` + simulation loop into `simulator.py`)
- `seqregtest.py` — requires PVA

---

## 5. New Modules

### 5.1 `xpm_seq/simulator.py` (extracted from `seqplot.py`)

**Engine class** (from `seqplot.py` lines 21-38): Holds simulation state.
```python
class Engine:
    request     # current event code request bitmask
    instr       # instruction pointer (index into instrset)
    frame       # current frame counter (bucket number)
    ccnt        # list of 4 conditional counters
    done        # True when sequence hits branch-to-self
    returnaddr  # for Call/Return instructions
```

**HeadlessSimulator** (based on `SeqUser.execute()`, lines 51-84): Iterates instructions,
collects `(frame, request)` pairs, counts event code assertions per bit.

**Script loading:** Reads a `.py` script, replaces `from psdaq.seq.seq import *` with
`from xpm_seq.seq import *`, then `exec(compile(...))` into a config dict — same pattern
as `seqplot.py` line 176-178.

### 5.2 `xpm_seq/rates.py`

Rate math utilities:
- `BASE_RATE = 910000 / 0.98`  (928571.43 Hz)
- `hz_to_period(rate_hz)` → `round(BASE_RATE / rate_hz)`
- `period_to_hz(period)` → `BASE_RATE / period`
- `all_subharmonics()` → all 100 divisors of 910000 (since 910000 = 2^4 × 5^4 × 7 × 13)
- `nearest_exact(rate_hz, count)` → N closest exact sub-harmonic rates

---

## 6. CLI Interfaces

### `xpm-generate periodic`
```
--rates 33000 35000          # Hz (mutually exclusive with --periods)
--periods 28 26              # bucket periods
--start 0 0                  # starting bucket offsets (default: all 0)
--descriptions "33kHz" "35kHz"
--repeat -1                  # -1 = infinite (default)
--marker "910kH"             # sync marker (default)
-o output.py                 # output file (default: stdout)
--json                       # emit JSON summary to stderr
```

### `xpm-generate train`
```
--train-spacing 910000       # buckets between trains
--bunch-spacing 1            # buckets between bunches
--bunches-per-train 100
--start-bucket 0
--repeat 0
--description "burst"
-o output.py
```

### `xpm-validate`
```
script.py                    # positional: script to validate
--time 0 0.98                # simulation window (seconds)
--engine 0                   # engine number (for event code offset)
--json                       # JSON output
```

JSON output schema:
```json
{
  "script": "33k_35k.py",
  "instruction_count": 53,
  "instruction_limit": 2048,
  "simulation_time_sec": 0.98,
  "event_codes": {
    "0": {"count": 32500, "rate_hz": 33163.3, "description": "33kHz base"},
    "1": {"count": 35000, "rate_hz": 35714.3, "description": "35kHz base"}
  },
  "warnings": [],
  "valid": true
}
```

### `xpm-ratecalc`
```
33000 35000                  # positional: rates in Hz
--period 28                  # reverse: period to rate
--list                       # show all 100 exact sub-harmonics
--json                       # JSON output
```

---

## 7. Output Script Compatibility

Generated scripts must contain `from psdaq.seq.seq import *` (NOT `from xpm_seq.seq import *`)
so they work with `seqprogram.py` on S3DF. The validator handles the mismatch by doing a
string replacement at load time. This means the same `.py` file works for both:
- **Local validation:** `xpm-validate` replaces the import before exec
- **Remote deployment:** `seqprogram.py` on S3DF uses the psdaq import natively

---

## 8. What This Replaces in HANDOFF.md

| HANDOFF.md Section | Status |
|---|---|
| Sections 1-6 (Problem, Background, Workflow, Categories, Code Locations, Docs) | **Still valid** — read these for domain context |
| Section 7 (Proposed Architecture) | **Superseded** — see this document |
| Section 8 (Constraints and Gotchas) | **Still valid** |
| Section 9 (Development Environment) | **Still valid** for S3DF; local dev uses this package instead |
| Section 10 (Milestones) | **Superseded** — see tasks.json |
| Sections 11-13 (Testing, Questions, Inventory) | **Still valid** |
