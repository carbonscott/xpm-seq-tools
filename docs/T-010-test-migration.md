# T-010: Migrate Tests to Single-File xpm-seq.py and Delete Old Package

## Summary

Migrated all 5 test files to import from the flat `xpm-seq.py` script (via importlib),
deleted the `xpm_seq/` package directory, and simplified `pyproject.toml`.
Baseline: 59 tests. Final: 59 tests — all passing.

## conftest.py importlib Pattern

The hyphen in `xpm-seq.py` prevents normal Python import syntax. `tests/conftest.py`
uses `importlib.util.spec_from_file_location` to load the script once and registers
it as `sys.modules["xpm_seq"]` at pytest collection time. All test files then use
plain `from xpm_seq import ...`.

```python
spec = importlib.util.spec_from_file_location("xpm_seq", _SCRIPT)
mod = importlib.util.module_from_spec(spec)
sys.modules["xpm_seq"] = mod
spec.loader.exec_module(mod)
```

## pyproject.toml Changes

| Field | Before | After | Why |
|-------|--------|-------|-----|
| `[build-system]` | setuptools | Removed | No package to build |
| `[project.scripts]` | 3 entry points | Removed | CLI is now `uv run --script xpm-seq.py` |
| `dependencies` | `["numpy"]` | Removed | numpy comes from PEP 723 header at runtime |
| `[tool.uv].dev-dependencies` | N/A | `["pytest", "numpy"]` | pytest for testing, numpy needed by conftest import |

Minimal `[project]` block (name + version) retained so `uv sync` resolves a venv.

## Test File Import Rewrites

### test_rates.py
- Before: `from xpm_seq.rates import (...)` + `from xpm_seq.globals import TPGSEC`
- After: `from xpm_seq import (BASE_RATE_HZ, FRAME_PERIOD_SEC, TPGSEC, all_subharmonics, ...)`

### test_generator.py
- Before: `from xpm_seq.periodicgenerator import ...` + `from xpm_seq.traingenerator import ...` + `from xpm_seq.cli.generate import _build_script` + inline `from xpm_seq.cli.generate import main`
- After: `from xpm_seq import PeriodicGenerator, TrainGenerator, _build_script` + inline `from xpm_seq import main`
- CLI test argv: added `"generate"` prefix (e.g., `main(["generate", "periodic", ...])`) since `main()` is now the unified CLI

### test_roundtrip.py
- Before: 7 submodule imports
- After: `from xpm_seq import (HeadlessSimulator, PeriodicGenerator, TPGSEC, ...)`

### test_simulator.py
- Before: `from xpm_seq.globals import TPGSEC` + `from xpm_seq.seq import preproc` + `from xpm_seq.simulator import ...`
- After: `from xpm_seq import Engine, HeadlessSimulator, TPGSEC, load_script, preproc`
- Inline imports: `from xpm_seq.seq import Wait, ...` → `from xpm_seq import Wait, ...`
- Inline import: `from xpm_seq.cli.validate import _validate_counters` → `from xpm_seq import _validate_counters`

### test_skill_problems.py
- Subprocess calls rewritten from `["xpm-ratecalc", ...]` to `["uv", "run", "--script", _SCRIPT, "ratecalc", ...]`
- Similarly for `xpm-generate` → `generate` subcommand and `xpm-validate` → `validate` subcommand
- `_SCRIPT` resolved via `Path(__file__).resolve().parent.parent / "xpm-seq.py"`

## load_script() Fix

When running as a standalone script (`uv run --script xpm-seq.py`), the `xpm_seq`
module isn't in `sys.modules`, so `from xpm_seq import *` inside exec'd scripts would
fail. Fixed by:

1. Stripping all import lines (`from psdaq.seq.seq import *`, `from xpm_seq.seq import *`,
   `from xpm_seq import *`) from loaded scripts
2. Injecting the instruction classes and utility functions directly into the exec namespace
   via `_seq_namespace()` helper

Also added `argv=None` parameter to `main()` so test_generator.py's CLI tests can
pass argument lists directly.

## Docker Smoke Test

Docker daemon was not available on this machine. The test command is:
```bash
docker run --rm -v $PWD:/w -w /w ghcr.io/astral-sh/uv:latest \
  uv run --script xpm-seq.py ratecalc 120 --json
```

## End-to-End Smoke Test Results

```
# ratecalc
uv run --script xpm-seq.py ratecalc 120 --json          → exits 0, valid JSON
uv run --script xpm-seq.py ratecalc --list --json        → 100 sub-harmonics

# generate → validate → golden diff
uv run --script xpm-seq.py generate periodic --periods 28 26 \
  --descriptions 33kHz 35kHz -o /tmp/golden_check.py     → exits 0
diff /tmp/golden_check.py tests/golden/33k_35k.py        → empty (byte-identical)
uv run --script xpm-seq.py validate /tmp/golden_check.py --engine 0 --json
                                                          → valid: true, ~33163 Hz / ~35714 Hz
```

## Test Counts

- Baseline (before T-010): 59 passed
- Final (after T-010): 59 passed
