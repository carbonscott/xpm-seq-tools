# T-007: Golden Reference Tests — Handoff Document

## Overview

This task created a comprehensive test suite (51 tests) using golden reference
scripts to verify the correctness of the xpm-seq-tools pipeline: rate math,
generation, simulation, and round-trip validation.

## Golden Reference Scripts

Four golden scripts live in `tests/golden/`:

| Script          | Generator          | Key Parameters                        | Expected Counts (per 910k frames)     |
|-----------------|--------------------|---------------------------------------|---------------------------------------|
| `33k_35k.py`   | PeriodicGenerator  | periods=[28,26], start=[0,0]          | bit 0: 32500, bit 1: 35000            |
| `single_rate.py`| PeriodicGenerator | period=[91], start=[0]                | bit 0: 10000                          |
| `burst.py`     | TrainGenerator     | train_spacing=910000, bunches=100     | bit 0: 199                            |
| `train.py`     | TrainGenerator     | train_spacing=91000, bunches=50, repeat=10 | bit 0: 990                       |

### Why These Scripts

- **33k_35k**: The canonical two-rate periodic case. Period 28 and 26 are exact
  sub-harmonics of 910000, so counts are exactly TPGSEC/period.
- **single_rate**: Simplest possible periodic (3 instructions). Verifies the
  basic loop works.
- **burst**: Infinite-repeat train with 100 bunches. Tests the TrainGenerator's
  loop structure with conditional branches.
- **train**: Finite-repeat train. Tests the repeat/countdown logic.

All golden scripts use `from psdaq.seq.seq import *` for S3DF compatibility.
`load_script()` replaces this with the local import at load time.

## Test Files

### `test_rates.py` (18 tests)

Verifies `xpm_seq.rates`:
- `all_subharmonics()` returns exactly 100 divisors of 910000
- `hz_to_period()` and `period_to_hz()` round-trip correctly for all sub-harmonics
- `nearest_exact()` returns results sorted by error percentage
- LCM of sub-harmonic periods divides TPGSEC
- Known conversions: hz_to_period(33000)=28, period_to_hz(28)≈33163.27

### `test_simulator.py` (13 tests)

Verifies `xpm_seq.simulator`:
- Engine initial state
- Golden script simulation counts match expected values
- `load_script()` handles psdaq import replacement
- Empty instrset returns empty events
- Macro expansion: `Wait(occ=5000)` expands correctly (occ > 4095 edge case)
- Overlapping conditional counter detection via `_validate_counters()`

### `test_generator.py` (12 tests)

Verifies `xpm_seq.periodicgenerator`, `xpm_seq.traingenerator`, and CLI:
- Instruction counts match golden values (53 for 33k_35k, 3 for single_rate)
- Output format: starts with `instrset = []`, ends with `Branch.unconditional`
- `merge=True` collapses all requests to `ControlRequest([0])`
- `_build_script()` includes psdaq import and seqcodes dict
- CLI entry points (`main()`) produce valid output files

### `test_roundtrip.py` (7 tests)

End-to-end: generate → write to file → load → preproc → simulate → verify:
- Two-rate periodic (28, 26) counts match TPGSEC/period
- Single rate (91) count matches
- Three simultaneous rates
- Train generator round-trip
- Instruction count preserved through load
- Non-zero start offsets produce correct total counts
- Non-exact sub-harmonics (period 27) count within ±1 of TPGSEC/period

## Edge Cases Covered

1. **Macro expansion (occ > 4095)**: `Wait(occ=5000)` expands to
   `FixedRateSync(occ=4095) + FixedRateSync(occ=905)` — tested in
   `test_macro_expansion_large_occ`.

2. **Overlapping conditional counters**: Two loops sharing counter 0 with
   overlapping address ranges — tested in `test_overlapping_counters_detected`.

3. **Non-exact sub-harmonics**: Period 27 doesn't divide 910000 evenly, so
   event count may be ±1 from floor division — tested in
   `test_roundtrip_rates_to_periods`.

4. **Empty instrset**: Simulator returns empty dict — tested in
   `test_simulate_empty_instrset`.

## How to Run

```bash
# From project root (requires numpy and pytest)
pip install -e .
pytest tests/ -v
```

## How to Verify

All 51 tests should pass:

```
tests/test_generator.py  — 12 passed
tests/test_rates.py      — 18 passed
tests/test_roundtrip.py  —  7 passed
tests/test_simulator.py  — 13 passed (+ 1 edge case for macro, 1 for counters)
```
