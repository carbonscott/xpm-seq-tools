# T-006: Packaging — Handoff Document

## What was done

Created `pyproject.toml` to make the `xpm_seq` package installable via pip,
with all three CLI tools registered as console entry points.

## pyproject.toml details

- **Build system:** setuptools (>= 64) with `setuptools.build_meta` backend
- **Package name:** `xpm-seq`
- **Version:** 0.1.0
- **Python requirement:** >= 3.9
- **Dependencies:** numpy (the only external dependency)

## Entry points

The three CLI tools are registered under `[project.scripts]`:

| Command        | Entry point                     |
|----------------|---------------------------------|
| `xpm-ratecalc` | `xpm_seq.cli.ratecalc:main`    |
| `xpm-generate` | `xpm_seq.cli.generate:main`    |
| `xpm-validate` | `xpm_seq.cli.validate:main`    |

Each CLI module has a `main(argv=None)` function that serves as the entry
point. The `argv=None` signature allows both console script invocation
(where `sys.argv` is used) and programmatic invocation with custom args.

## Why numpy is the only dependency

The vendored modules from lcls2 use numpy for array operations in the
simulation engine. All other functionality (argparse, json, etc.) is from
the Python standard library.

## How to verify

```bash
# Install in editable mode
pip install -e .

# Verify all three commands are available
xpm-ratecalc --help
xpm-generate --help
xpm-validate --help

# Quick functional test
xpm-ratecalc 33000 35000
xpm-generate periodic --rates 33000 35000 --descriptions "33kHz" "35kHz"
```

## Notes

- The package uses `setuptools.build_meta` as the build backend (not the
  newer `setuptools.backends._legacy:_Backend`) for compatibility with
  older pip/setuptools versions on Python 3.9.
- Editable installs (`pip install -e .`) are supported for development.
