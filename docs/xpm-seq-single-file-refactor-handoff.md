# xpm-seq-tools Single-File Refactor: Intern Handoff

## 1. TL;DR

Collapse the `xpm-seq-tools` Python package (~13 files across `xpm_seq/` and `xpm_seq/cli/`) into **one self-contained PEP 723 script** with a unified subcommand CLI, so it can be deployed as a single file (no `pip install`, no venv, no package structure). The existing test suite must still pass.

- **Repo to modify (you own write access via the org):** `git@github.com:carbonscott/xpm-seq-tools.git`
- **Target branch:** new branch `single-file-refactor`, open a PR against `main` when done
- **Scope:** source rewrite inside `xpm-seq-tools` only. You do **not** need to touch `deploy-opencode` or any shared deployment. That's a follow-up the maintainer will do after your PR merges.

---

## 2. Background: What xpm-seq Does

### Context

LCLS-II has an **XPM (Timing Pattern Manager)** that programs beam-trigger sequences for experiment hutches. Users need to generate small Python programs that the XPM "sequence engine" executes to fire event codes at specific rates (e.g. "give me a 120 Hz trigger and a 10 Hz trigger in sync"). The xpm-seq-tools repo provides three CLIs:

| CLI | Purpose |
|-----|---------|
| `xpm-ratecalc` | Given a target rate in Hz, find the nearest exact sub-harmonic of the 928,571 Hz base rate |
| `xpm-generate` | Generate a Python sequence script (periodic or train/burst pattern) that the XPM can load |
| `xpm-validate` | Simulate a generated script against the sequence engine model and report per-event-code rates / instruction count / warnings |

The combined workflow is: **ratecalc → generate → validate → deploy**. (Deployment is a separate tool, `seqprogram.py`, which is out of scope here — we just produce scripts that it consumes.)

### Why we care

The maintainer is deploying this tool into a shared multi-user environment at SLAC (`/sdf/group/lcls/ds/dm/apps/dev/`). In that environment, the cleanest tools are **single-file PEP 723 scripts** that drop straight into a shared `bin/` directory — no venv management, no `pip install` step per user, no per-Python-version rebuilds. An existing reference tool, `docs-index.py`, already lives there and works exactly this way.

Multi-file Python packages still work in that environment, but they require a deployed venv + symlinks and are noticeably more work to maintain and upgrade. **If we can get xpm-seq-tools into single-file form, it gets the same first-class deployment story as `docs-index`.**

---

## 3. Current Repo Structure

```
xpm-seq-tools/
├── pyproject.toml              # setuptools build, numpy dep, 3 console_scripts entry points
├── xpm_seq/
│   ├── __init__.py
│   ├── cli/
│   │   ├── __init__.py
│   │   ├── generate.py         # xpm-generate entry point (argparse main())
│   │   ├── ratecalc.py         # xpm-ratecalc entry point
│   │   └── validate.py         # xpm-validate entry point
│   ├── globals.py              # constants (base rate, bucket counts, markers, etc.)
│   ├── rates.py                # sub-harmonic math, rate ↔ period lookup
│   ├── seq.py                  # instruction set / sequence container
│   ├── tsdef.py                # low-level timing-system definitions (vendored from upstream)
│   ├── periodicgenerator.py    # periodic-pattern generator
│   ├── traingenerator.py       # train/burst-pattern generator
│   └── simulator.py            # engine simulator used by xpm-validate
├── tests/
│   ├── test_rates.py
│   ├── test_generator.py
│   ├── test_roundtrip.py
│   ├── test_simulator.py
│   └── golden/                 # golden-output Python scripts used as regression fixtures
│       ├── 33k_35k.py
│       ├── burst.py
│       ├── single_rate.py
│       └── train.py
└── docs/                       # design docs T-001..T-008 (read these for domain background)
```

### Current entry points (from `pyproject.toml`)

```toml
[project.scripts]
xpm-generate = "xpm_seq.cli.generate:main"
xpm-validate = "xpm_seq.cli.validate:main"
xpm-ratecalc = "xpm_seq.cli.ratecalc:main"
```

### External dependencies

Just **numpy**. Python >=3.9.

### Read these first

Before touching code, read — in this order:

1. `README.md` and `CLAUDE.md` in the repo root (high-level overview)
2. `docs/T-003-ratecalc.md`, `docs/T-004-generator.md`, `docs/T-005-validator.md` — design notes for each CLI
3. `xpm_seq/globals.py` — the constants you'll need to understand every other module
4. `xpm_seq/cli/*.py` — the three `main()` functions, to understand what each CLI's surface looks like
5. `tests/test_*.py` — the contract you must preserve

---

## 4. Target Structure

After your refactor, the repo should look like:

```
xpm-seq-tools/
├── pyproject.toml              # simplified — no more console_scripts, no package
├── xpm-seq.py                  # THE single file. PEP 723 header + all code + argparse CLI
├── tests/
│   ├── test_rates.py           # updated to import from xpm-seq.py (see §6)
│   ├── test_generator.py
│   ├── test_roundtrip.py
│   ├── test_simulator.py
│   └── golden/                 # unchanged
├── README.md                   # updated usage examples
├── CLAUDE.md                   # updated
└── docs/                       # unchanged
```

The `xpm_seq/` package directory **goes away entirely** at the end.

### Unified CLI

Three existing entry points collapse into one subcommand CLI:

| Old | New |
|-----|-----|
| `xpm-ratecalc 120 --json` | `xpm-seq ratecalc 120 --json` |
| `xpm-generate periodic --rates 120 --descriptions "beam" -o out.py --json` | `xpm-seq generate periodic --rates 120 --descriptions "beam" -o out.py --json` |
| `xpm-validate out.py --engine 0 --json` | `xpm-seq validate out.py --engine 0 --json` |

Use `argparse` with subparsers. Keep every flag the existing CLIs accept — this is a **drop-in rename**, not a flag redesign. (If you find a flag that's broken or redundant, leave a comment in the PR but don't change behavior.)

### PEP 723 header

The top of `xpm-seq.py` must look like this:

```python
#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "numpy",
# ]
# ///
"""xpm-seq: LCLS-II XPM timing sequence CLI (ratecalc / generate / validate).

Usage:
    xpm-seq ratecalc <rate1> <rate2> ... [--json] [--list]
    xpm-seq generate periodic --rates ... --descriptions ... -o FILE [flags]
    xpm-seq generate train --train-spacing ... [flags]
    xpm-seq validate <script.py> --engine N [--json]
"""

import argparse
import json
import sys
# ... all other imports

# ... all code from the flattened modules ...

def main() -> int:
    parser = argparse.ArgumentParser(prog="xpm-seq")
    sub = parser.add_subparsers(dest="command", required=True)
    _add_ratecalc_parser(sub)
    _add_generate_parser(sub)
    _add_validate_parser(sub)
    args = parser.parse_args()
    return args.func(args)

if __name__ == "__main__":
    sys.exit(main())
```

### PEP 723 primer

PEP 723 lets a single Python file declare its own dependencies in a comment block at the top. `uv run --script foo.py` reads that block, builds an ephemeral cached venv for those deps, and runs the script. **Users don't need to pre-install anything.** First run is slow (cold resolve), later runs are fast. The existing `dev/bin/docs-index.py` does exactly this with zero deps; yours will be the same pattern, just with `numpy` in the dependencies list.

Test it locally:

```bash
uv run --script xpm-seq.py ratecalc 120 --json
```

---

## 5. Refactor Plan (recommended order)

Work in small, test-green commits. After each step the test suite should still pass (you'll expand what "pass" means as you go).

### Step 1 — Baseline (no code changes yet)

```bash
git checkout -b single-file-refactor
uv sync
uv run pytest
```

Record which tests pass on `main`. This is your regression baseline. If any test is already broken, flag it in the PR description — don't try to fix pre-existing failures.

### Step 2 — Create a skeleton `xpm-seq.py`

Create the file with the PEP 723 header, a stub `main()` that calls `argparse`, and all three subparsers wired to dummy `func` callbacks that print `"TODO: <cmd>"`. Confirm:

```bash
uv run --script xpm-seq.py ratecalc --help
uv run --script xpm-seq.py generate --help
uv run --script xpm-seq.py validate --help
```

Commit.

### Step 3 — Flatten modules one at a time, bottom-up

Order matters: flatten **dependencies before dependents**. The import graph from shallowest to deepest is roughly:

1. `globals` (no internal deps)
2. `tsdef` (depends on globals — maybe)
3. `rates` (depends on globals)
4. `seq` (depends on globals, tsdef)
5. `periodicgenerator`, `traingenerator` (depend on rates, seq)
6. `simulator` (depends on seq, tsdef)
7. `cli/ratecalc`, `cli/generate`, `cli/validate` (depend on everything above)

**Verify the actual graph yourself** with `grep -rn "from xpm_seq" xpm_seq/` before you start — don't trust my sketch above.

For each module:

- Copy its top-level symbols (functions, classes, constants) into `xpm-seq.py` in the same dependency order.
- Replace any `from xpm_seq.X import Y` with direct references (everything is in one namespace now).
- Keep section-header comments so the file stays navigable:
  ```python
  # ============================================================
  # rates — sub-harmonic math (was xpm_seq/rates.py)
  # ============================================================
  ```
- After each module, run the subset of tests that cover it. Keep importing from the old package for tests you haven't migrated yet — see Step 5.

### Step 4 — Wire the subcommand CLI

Convert each `main()` in `xpm_seq/cli/*.py` into an `_add_<cmd>_parser(sub)` function that:

- Creates its subparser
- Adds its flags
- Sets `parser.set_defaults(func=_<cmd>_run)`

And a corresponding `_<cmd>_run(args) -> int` function that contains what the old `main()` used to do, minus the `argparse.ArgumentParser()` construction.

**Preserve stderr/stdout conventions exactly.** Note from the existing SKILL.md: `--json` in `xpm-generate` emits its summary to **stderr**, not stdout. Don't accidentally redirect.

### Step 5 — Migrate the tests

Tests currently import from the package:

```python
from xpm_seq.rates import find_nearest_subharmonic
```

Change them to import from the flattened module. Two options — pick one and apply consistently:

**Option A — import via module path (recommended):**

```python
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "xpm_seq_single",
    Path(__file__).resolve().parent.parent / "xpm-seq.py",
)
xpm_seq = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(xpm_seq)

# then:
xpm_seq.find_nearest_subharmonic(...)
```

Put this in `tests/conftest.py` so every test file gets `xpm_seq` as a fixture or module-level import.

Note: the hyphen in `xpm-seq.py` means you can't do a plain `import xpm_seq` — Python identifiers can't contain hyphens. Either use `importlib` (above) or rename the file to `xpm_seq.py` with an underscore and have a thin wrapper script `xpm-seq` (no extension) that `exec`s it. **I recommend sticking with `xpm-seq.py` + `importlib` in tests; it's uglier in tests but cleaner for the deployed artifact name.**

**Option B — subprocess-driven integration tests:**

Drop the unit tests entirely and only keep tests that run `uv run --script xpm-seq.py <cmd>` in a subprocess, compare stdout/stderr/exit codes against golden outputs. Simpler but slower and less granular. Only do this if Option A turns out to be painful.

Whichever you pick, `pytest` must exit 0 after you're done.

### Step 6 — Update `pyproject.toml`

After all tests pass against the single file, simplify `pyproject.toml`:

- Remove `[project.scripts]` entirely (no more console scripts).
- Remove the package discovery configuration.
- Keep `[project]` with name/version/description so `uv sync` still works for development and tests.
- Dependencies can be pared down to just `pytest` in `[tool.uv]` dev deps, since `numpy` now comes from the PEP 723 header at runtime.

The goal: `uv sync` + `uv run pytest` still Just Works, but nothing installs the old `xpm_seq` package anymore.

### Step 7 — Delete the old package

```bash
rm -rf xpm_seq/
```

Run the full test suite one more time. Commit. Done.

### Step 8 — Update `README.md` and `CLAUDE.md`

Rewrite usage examples to use `xpm-seq <subcommand>` form. Remove install instructions that reference `pip install` or `uv tool install` of the package; replace with:

```bash
# No install needed — uv handles deps on first run.
uv run --script xpm-seq.py ratecalc 120 --json

# Or make it executable:
chmod +x xpm-seq.py
./xpm-seq.py ratecalc 120 --json
```

---

## 6. Testing & Acceptance

### What passes as "done"

1. `uv run pytest` exits 0 with the same number of passing tests as on `main` (≥ baseline from Step 1).
2. All three subcommands are invokable:
   ```bash
   uv run --script xpm-seq.py ratecalc 120 --json
   uv run --script xpm-seq.py ratecalc --list --json
   uv run --script xpm-seq.py generate periodic --rates 120 10 --descriptions "beam" "diag" -o /tmp/out.py --json
   uv run --script xpm-seq.py validate /tmp/out.py --engine 0 --json
   ```
   Each of these exits 0 and produces plausible output (ratecalc returns sub-harmonic info, generate writes a Python file, validate reports `valid: true`).
3. The `xpm_seq/` directory no longer exists in the repo.
4. `xpm-seq.py` runs on a clean machine with only `uv` installed (no pre-existing `numpy`). Test this in a fresh Docker container or a scratch directory:
   ```bash
   docker run --rm -v $PWD:/w -w /w ghcr.io/astral-sh/uv:latest \
       uv run --script xpm-seq.py ratecalc 120 --json
   ```
5. The golden test scripts in `tests/golden/` still round-trip correctly — i.e. validating each one produces the expected rate breakdown. This is your regression net against silent behavioral drift during the flatten.

### Manual smoke test

Generate a known good script and validate it end-to-end:

```bash
uv run --script xpm-seq.py ratecalc 33000 35000 --json
uv run --script xpm-seq.py generate periodic \
    --rates 33000 35000 \
    --descriptions "e1" "e2" \
    -o /tmp/smoke.py --json
uv run --script xpm-seq.py validate /tmp/smoke.py --engine 0 --json
diff /tmp/smoke.py tests/golden/33k_35k.py  # should be identical modulo comments/timestamps
```

If the `diff` shows semantic differences, the flatten introduced a bug. Investigate before submitting the PR.

---

## 7. Gotchas

- **Hyphen in filename.** `xpm-seq.py` is valid on the filesystem but not a valid Python module name, so tests can't `import xpm_seq` directly from it. Use `importlib.util.spec_from_file_location` as shown in Step 5.
- **PEP 723 + numpy cold start.** First invocation on a machine with no `uv` cache will take several seconds while numpy is downloaded/cached. This is expected and matches the `docs-index` tradeoff. Don't "fix" it.
- **`uv run --script` vs `uv run`.** The `--script` flag is what tells `uv` to read the PEP 723 header. Without it, `uv` tries to find a `pyproject.toml` and run inside its environment — different behavior. Always use `--script` when invoking the flattened file directly.
- **`--json` goes to stderr for `generate`.** Don't break this. Check `tests/` for any subprocess capture that distinguishes streams.
- **Numpy version.** Pin if the existing tests depend on a specific numpy version (check `pyproject.toml` on `main`). If current repo says just `numpy`, leave it as `numpy` in the PEP 723 block.
- **`seqprogram.py` is not yours.** The generated scripts are consumed by an external `seqprogram.py` that runs on S3DF. You don't need access to it — just make sure the generated Python file format is byte-for-byte identical to what `main` produces (that's what the golden tests check).
- **Don't refactor behavior.** If you see code you'd rewrite for style, resist. Keep the refactor as a pure mechanical flatten. Behavior changes belong in a separate PR.

---

## 8. Deliverable

Open a PR against `carbonscott/xpm-seq-tools:main` with:

- Branch: `single-file-refactor`
- Title: `refactor: collapse package into single PEP 723 script`
- Description must include:
  - One-line summary
  - Link back to this handoff doc (copy-paste the file into the PR description if the original isn't accessible)
  - Baseline test count from Step 1, final test count after refactor (should match or be higher)
  - Output of the Docker smoke test from §6.4 (to prove it works on a clean machine)
  - Any flags or behaviors you noticed were broken on `main` and left alone (do not fix in this PR)
- Assign `@carbonscott` as reviewer.

After the PR merges, the maintainer will do a small follow-up in `deploy-opencode` to drop `xpm-seq.py` into `/sdf/group/lcls/ds/dm/apps/dev/bin/` alongside `docs-index.py`. **You do not need to touch `deploy-opencode`.**

---

## 9. References

| | Link |
|---|---|
| Repo to modify | https://github.com/carbonscott/xpm-seq-tools |
| The skill that drives this tool | https://github.com/carbonscott/xpm-seq-skills |
| PEP 723 spec | https://peps.python.org/pep-0723/ |
| `uv run --script` docs | https://docs.astral.sh/uv/guides/scripts/ |
| Reference single-file tool (read its `docs-index.py`) | `/sdf/group/lcls/ds/dm/apps/dev/bin/docs-index.py` on any SDF machine. Compact example of the same pattern with zero external deps. |
| LCLS XPM design context | `docs/T-001..T-008.md` inside the xpm-seq-tools repo |

---

## 10. Estimated Effort

- Reading / orientation: **0.5 day**
- Steps 1–4 (flatten + CLI): **1 day**
- Steps 5–6 (test migration + pyproject cleanup): **0.5 day**
- Steps 7–8 (docs + PR): **0.5 day**
- Buffer for gotchas: **0.5 day**

Total: **~3 days** for an intern comfortable with Python packaging and `argparse`. Less if they've seen PEP 723 before.

Ask the maintainer (Cong) for help if you get stuck for more than an hour on any single step — especially anything involving `seq.py` / `simulator.py` / `tsdef.py`, which contain the most domain-specific code.
