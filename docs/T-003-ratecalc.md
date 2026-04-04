# T-003: Rate Calculator — Handoff Document

**Date:** 2026-04-03
**Story:** Build rate calculator (`xpm_seq/rates.py` + `xpm_seq/cli/ratecalc.py`)

---

## 1. What Was Built

Two modules:

- **`xpm_seq/rates.py`** — Pure-Python rate math utilities (no external dependencies).
- **`xpm_seq/cli/ratecalc.py`** — CLI wrapper (`xpm-ratecalc`) that exposes the rate
  math as a command-line tool with human-readable and JSON output.

---

## 2. The 910,000 Bucket / 0.98 Second Framework

The LCLS-II accelerator produces exactly **910,000 beam buckets** in **0.98 seconds**
(not 1.0 second). This gives a base rate:

```
BASE_RATE_HZ = 910,000 / 0.98 ≈ 928,571.43 Hz
```

All periodic timing rates are expressed as integer **bucket periods** — the number of
buckets between consecutive event code assertions. A period of 28 means "fire every
28th bucket," yielding an actual rate of `928,571 / 28 ≈ 33,163 Hz`.

---

## 3. Sub-Harmonics: Why 910,000 Has Exactly 100 Divisors

For a periodic rate to repeat *exactly* within one 0.98-second cycle, its period must
divide evenly into 910,000. The prime factorization is:

```
910,000 = 2^4 × 5^4 × 7 × 13
```

The number of divisors is `(4+1)(4+1)(1+1)(1+1) = 100`. These 100 divisors are the
only bucket periods that produce exact sub-harmonic rates with no remainder.

`all_subharmonics()` returns all 100 sorted divisors. Periods that are NOT divisors of
910,000 will still work in the timing system (the engine loops back after 910,000
buckets), but won't produce a rate that divides the cycle exactly — there will be a
"short" final period in each cycle.

---

## 4. Key Functions in `rates.py`

| Function | Purpose |
|----------|---------|
| `hz_to_period(rate_hz)` | `round(BASE_RATE_HZ / rate_hz)` → nearest integer period |
| `period_to_hz(period)` | `BASE_RATE_HZ / period` → actual Hz for that period |
| `all_subharmonics()` | All 100 divisors of 910,000, sorted ascending |
| `nearest_exact(rate_hz, count)` | N closest exact sub-harmonic rates, sorted by error |

**Important:** `hz_to_period()` rounds to the nearest integer period, which may or may
not be an exact sub-harmonic. The CLI reports whether each period is exact via the
`exact_subharmonic` field.

---

## 5. CLI Interface (`xpm-ratecalc`)

```
xpm-ratecalc 33000 35000           # look up two rates
xpm-ratecalc 33000 35000 --json    # JSON output
xpm-ratecalc --period 28           # reverse: period → Hz
xpm-ratecalc --list                # all 100 exact sub-harmonics
xpm-ratecalc --list --json         # same, as JSON
```

The `--period` flag can be repeated: `--period 28 --period 26`.

### JSON Output Schema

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
  ],
  "periods": [
    {
      "period": 28,
      "actual_rate_hz": 33163.27,
      "exact_subharmonic": true
    }
  ],
  "subharmonics": [
    {"period": 1, "rate_hz": 928571.43},
    ...
  ]
}
```

Only the sections relevant to the flags used are included.

---

## 6. How to Verify

```bash
# Basic function tests
python -c "from xpm_seq.rates import *; assert hz_to_period(33000) == 28"
python -c "from xpm_seq.rates import *; assert len(all_subharmonics()) == 100"
python -c "from xpm_seq.rates import *; assert abs(period_to_hz(28) - 33163.27) < 1"

# CLI tests
python -m xpm_seq.cli.ratecalc 33000 35000
python -m xpm_seq.cli.ratecalc --period 28
python -m xpm_seq.cli.ratecalc --list --json | python -c "import sys,json; d=json.load(sys.stdin); assert len(d['subharmonics'])==100"
```

---

## 7. Dependencies on Other Stories

- **Uses:** `xpm_seq/globals.py` (vendored in T-001) for the `TPGSEC = 910000` constant.
- **Used by:** T-004 (generator CLI uses `hz_to_period` for `--rates` flag) and T-008 (CLAUDE.md documents this tool).
