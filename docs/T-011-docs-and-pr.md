# T-011: Update README.md and CLAUDE.md and Open PR

**PR:** https://github.com/carbonscott/xpm-seq-tools/pull/2

## Summary

Updated all user-facing documentation to reflect the single-file `xpm-seq.py`
invocation form. Created `README.md` (did not exist previously). Appended a
post-refactor note to `ARCHITECTURE.md` so future agents aren't misled by the
multi-file layout description.

## Changes by File

### CLAUDE.md

- **Install line:** `pip install -e .` replaced with `uv run --script xpm-seq.py <subcommand>`
  and `chmod +x` alternative.
- **Tool section headers:** Renamed from `### xpm-ratecalc`, `### xpm-generate`,
  `### xpm-validate` to `### ratecalc`, `### generate`, `### validate`.
- **Every command example:** Prefixed with `uv run --script xpm-seq.py`.
- **Typical Workflow steps 1-3:** Updated to reference subcommand form.
- **Notes section:** Updated `xpm-generate` / `xpm-ratecalc` references to
  bare subcommand names.
- **Unchanged:** JSON output schemas, domain constraint sections (910k buckets,
  8 engines, 2048-instruction limit, event code allocation), `seqprogram.py`
  deployment example.

### README.md (new)

Created with:
- Quick start section showing `uv run --script` and `chmod +x` alternatives
- All three subcommands with usage examples
- Typical workflow (ratecalc -> generate -> validate -> deploy)
- Development section (`uv sync` + `uv run pytest`)

### .lnb/artifacts/ARCHITECTURE.md

Appended "Post-T-011 Note" section with a mapping table from old CLI names
to new subcommand form, and a pointer to current docs. The original multi-file
layout description is preserved for historical context.

### .lnb/artifacts/HANDOFF.md

No changes needed — `grep` confirmed no references to `xpm-generate`,
`xpm-validate`, `xpm-ratecalc`, or `pip install` in this file.

## Test Counts

- Baseline (T-009 start): 59 passed
- Final (T-010 end): 59 passed
- After T-011 docs changes: 59 passed (docs-only changes, no code touched)

## Docker Smoke Test

Docker daemon was not available on this machine. The command is:
```bash
docker run --rm -v $PWD:/w -w /w ghcr.io/astral-sh/uv:latest \
  uv run --script xpm-seq.py ratecalc 120 --json
```
This was successfully validated during T-010.

## Flag Inconsistencies on main

One known issue documented in T-009-flatten.md: the golden file
`tests/golden/33k_35k.py` was generated with `--periods 28 26`, not
`--rates 33000 35000`. Using `--rates 33000 35000` produces periods [28, 27]
which differs. This is pre-existing behavior, not introduced by the refactor.
