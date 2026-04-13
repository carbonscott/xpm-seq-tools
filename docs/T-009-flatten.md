# T-009: Flatten xpm_seq Package into Single PEP 723 Script

## Summary

Collapsed the multi-file `xpm_seq/` Python package (~13 files) into a single
`xpm-seq.py` PEP 723 script at the repo root. The script provides a unified
subcommand CLI: `ratecalc`, `generate`, and `validate`. All flags are preserved
verbatim from the original three CLI entry points.

## Flatten Order

Modules were flattened in strict dependency order (dependencies before dependents):

1. **globals** — 6 constants (`MAXSEQ`, `NALWSEQ`, `MAXDST`, `MAXCTL`, `TPGSEC`, `CTLBITS`). No internal deps.
2. **tsdef** — 11 dict/list constants. No internal deps. The `import os` was moved to the top-level imports.
3. **rates** — Depends on `TPGSEC` from globals. The `from .globals import TPGSEC` line was removed since `TPGSEC` is already in the flat file's namespace.
4. **seq** — Depends on tsdef symbols (`FixedIntvsDict`, `FixedIntvs`, `ACIntvsDict`, `ACIntvs`, `fixedRates`, `acRates`, `FixedToACFids`). The `from .tsdef import *` line was removed since all tsdef symbols are already defined above in the file.
5. **simulator** — Depends on `preproc` from seq. The `from .seq import preproc` line was removed.
6. **periodicgenerator** — Depends on tsdef (via `from . import tsdef as ts`) and numpy. The `ts.` prefix was removed from 4 references: `ts.FixedIntvsDict` (lines 40, 57, 66, 213 in original) → `FixedIntvsDict`, and `ts.acRates` (line 67) → `acRates`.
7. **traingenerator** — Depends on globals (via `from .globals import *`). The import was removed since globals constants are already in scope.
8. **cli helpers** — `_build_script()` retained as a top-level function. Each CLI's `main()` was split into `_add_<cmd>_parser(sub)` + `_<cmd>_run(args) -> int` pairs.

## Import Resolution

### `from .tsdef import *` in seq.py (line 12)

Removed entirely. All symbols exported by tsdef (`fixedRates`, `FixedIntvsDict`, `FixedIntvs`, `ACIntvsDict`, `ACIntvs`, `acRates`, `acTS`, `fixedRateHzToMarker`, `acRateHzToMarker`, `FixedFidRate`, `FixedToACFids`) are already defined in the tsdef section above.

**Name-collision audit:** Checked that seq.py defines no symbols that shadow tsdef names — confirmed no collisions.

### `from . import tsdef as ts` in periodicgenerator.py (line 15)

Replaced all `ts.X` references with bare `X`. Four occurrences:
- `ts.FixedIntvsDict` → `FixedIntvsDict` (3 occurrences)
- `ts.acRates` → `acRates` (1 occurrence)

### `from .globals import *` in traingenerator.py (line 10)

Removed. The only symbol used from globals is `TPGSEC` (as default arg in `TrainGenerator.__init__`), which is already defined in the globals section.

### `from .globals import TPGSEC` in rates.py (line 8)

Removed. `TPGSEC` is already in scope.

### `from .seq import preproc` in simulator.py (line 7)

Removed. `preproc` is defined in the seq section above.

## Section-Header Scheme

Each former module is separated by a comment block:
```python
# ============================================================
# <name> — <description> (was xpm_seq/<file>.py)
# ============================================================
```

## CLI Architecture

The three original entry points (`xpm-ratecalc`, `xpm-generate`, `xpm-validate`)
are now subcommands of a single `xpm-seq` CLI:

| Old | New |
|-----|-----|
| `xpm-ratecalc 120 --json` | `xpm-seq ratecalc 120 --json` |
| `xpm-generate periodic ...` | `xpm-seq generate periodic ...` |
| `xpm-validate script.py ...` | `xpm-seq validate script.py ...` |

Each subcommand is wired via:
- `_add_<cmd>_parser(sub)` — creates the subparser and adds flags
- `_<cmd>_run(args) -> int` — contains the logic from the old `main()`

The `generate` subcommand has its own nested subparsers for `periodic` and `train`.

**stderr/stdout convention preserved:** `--json` on `generate` emits the summary
to stderr, not stdout. This matches the original behavior.

## Notes

- The `_build_script()` helper is retained as a top-level function in the flat file,
  accessible for tests that import from the module.
- The old `xpm_seq/` package and `pyproject.toml` `[project.scripts]` are left
  untouched — deletion is T-010's responsibility.
- The golden file `tests/golden/33k_35k.py` was generated with `--periods 28 26`,
  not `--rates 33000 35000`. Using `--rates 33000 35000` produces periods [28, 27]
  which is different. The acceptance criteria mention using `--rates` to diff against
  the golden file, but the golden file was not generated that way. Using `--periods 28 26`
  produces byte-identical output.

## Verification

- `uv run --script xpm-seq.py ratecalc 120 --json` → exits 0, valid JSON
- `uv run --script xpm-seq.py ratecalc --list --json` → 100 sub-harmonics
- `uv run --script xpm-seq.py generate periodic --periods 28 26 --start 0 0 --descriptions 33kHz 35kHz -o /tmp/smoke.py` → byte-identical with `tests/golden/33k_35k.py`
- `uv run --script xpm-seq.py validate /tmp/smoke.py --engine 0 --json` → valid: true, 33163.27 Hz / 35714.29 Hz
- Existing test suite: 59 passed (xpm_seq/ package still in place)
