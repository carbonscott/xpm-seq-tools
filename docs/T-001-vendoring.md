# T-001: Vendor Core Modules into Standalone xpm_seq Package

**Status:** Complete
**Date:** 2026-04-03
**Source:** slac-lcls/lcls2 commit `c8bbd1a69e7a7a42ce6ac6e63cf4078ae04b8fe7`

---

## What Was Done

Five files from the `psdaq` package in the `slac-lcls/lcls2` GitHub repo were
copied into a new local `xpm_seq/` Python package, with import paths fixed so
they work standalone (no psdaq installation needed).

## Files Copied and Changes Made

### 1. `xpm_seq/tsdef.py` (from `psdaq/psdaq/configdb/tsdef.py`)

**Purpose:** Defines timing marker names, rates, and intervals for both UED and
LCLS-II modes. Every other module depends on this (via `import *`).

**Changes:**
- Removed `import socket` and the `if 'ued' in socket.gethostname()` branch
- Replaced with `os.environ.get('XPM_SEQ_MODE')` check
- Default (no env var): LCLS-II definitions (910,000 buckets/0.98s)
- `XPM_SEQ_MODE=ued`: UED definitions (500,000 buckets)

**Why:** The original used hostname detection to switch between UED and LCLS-II
mode (machines named `ued*` get UED definitions). This doesn't work outside SLAC.
The env var approach is explicit and works anywhere.

### 2. `xpm_seq/seq.py` (from `psdaq/psdaq/seq/seq.py`)

**Purpose:** Core instruction set — all instruction classes (`FixedRateSync`,
`ACRateSync`, `Branch`, `ControlRequest`, `CheckPoint`, `BeamRequest`, `Call`,
`Return`) plus macro classes (`Wait`, `WaitA`) and utility functions (`preproc`,
`validate`, `relocate`).

**Changes:**
- Line 1: `from psdaq.configdb.tsdef import *` → `from .tsdef import *`
- Everything else is byte-for-byte identical

### 3. `xpm_seq/globals.py` (from `psdaq/psdaq/seq/globals.py`)

**Purpose:** Constants — `TPGSEC = 910000`, `MAXSEQ`, `MAXDST`, `MAXCTL`, `CTLBITS`.

**Changes:** None. Copied as-is.

### 4. `xpm_seq/periodicgenerator.py` (from `psdaq/psdaq/seq/periodicgenerator.py`)

**Purpose:** `PeriodicGenerator` class that produces interleaved periodic patterns.
Takes period/start bucket lists, outputs Python source code strings.

**Changes:**
- `import psdaq.configdb.tsdef as ts` → `from . import tsdef as ts`

### 5. `xpm_seq/traingenerator.py` (from `psdaq/psdaq/seq/traingenerator.py`)

**Purpose:** `TrainGenerator` class for pulse train patterns (N bunches at X
spacing, repeated every Y buckets).

**Changes:** None needed — the upstream file already used `from .globals import *`
(relative import). Added header comment noting source.

## How to Verify

```bash
# Basic import test (seq.py + tsdef.py)
python -c "from xpm_seq.seq import *; print(FixedRateSync('910kH', 1))"
# Expected: FixedRateSync(929kHz) # occ(1)

# PeriodicGenerator import (requires numpy)
python -c "from xpm_seq.periodicgenerator import PeriodicGenerator; print('OK')"

# TrainGenerator import
python -c "from xpm_seq.traingenerator import TrainGenerator; print('OK')"

# UED mode override
XPM_SEQ_MODE=ued python -c "from xpm_seq.tsdef import FixedIntvsDict; print(list(FixedIntvsDict.keys()))"
# Expected: ['500kH', '100kH', '50kH', '10kH', '5kH', '1kH', '500H', '1H']
```

## Dependencies

- **numpy** — used by `periodicgenerator.py` for `numpy.lcm.reduce()` and `numpy.max()`
- No other external dependencies

## Notes for Future Stories

- The `validate()` function in `seq.py` hardcodes `from psdaq.seq.seq import *`
  when loading external scripts via `exec()`. This is correct for loading scripts
  written for the upstream psdaq environment. T-002 (simulator) and T-005
  (validator CLI) will need to handle import replacement at load time.
- `periodicgenerator.py` and `traingenerator.py` produce Python source code
  strings (not instruction objects). The `self.instr` list contains strings like
  `'instrset.append( ControlRequest([0, 1]) )'` which are meant to be `exec()`'d.
