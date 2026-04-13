# XPM Timing Sequence Tools

Single-file PEP 723 CLI for creating and validating XPM timing sequence scripts
for LCLS-II. No install needed — `uv` handles dependencies on first run.

## Quick Start

```bash
# No install step — just run:
uv run --script xpm-seq.py ratecalc 120 --json

# Or make it executable:
chmod +x xpm-seq.py
./xpm-seq.py ratecalc 120 --json
```

## Subcommands

### ratecalc — Check rate feasibility

Convert Hz to bucket periods and enumerate exact sub-harmonic rates.

```bash
# Look up rates
uv run --script xpm-seq.py ratecalc 33000 35000 --json

# Reverse lookup: period to Hz
uv run --script xpm-seq.py ratecalc --period 28 --json

# List all 100 exact sub-harmonic rates
uv run --script xpm-seq.py ratecalc --list --json
```

### generate — Produce sequence scripts

Generate `.py` sequence scripts compatible with `seqprogram.py` on S3DF.

```bash
# Periodic sequences from Hz (auto-converts to periods)
uv run --script xpm-seq.py generate periodic --rates 33000 35000 \
  --descriptions "33kHz" "35kHz" -o 33k_35k.py --json

# Periodic sequences from bucket periods directly
uv run --script xpm-seq.py generate periodic --periods 28 26 --start 0 0 \
  --descriptions "33kHz" "35kHz" -o 33k_35k.py --json

# Train (burst) sequences
uv run --script xpm-seq.py generate train --train-spacing 910000 --bunch-spacing 1 \
  --bunches-per-train 100 --description "burst" -o burst.py --json
```

### validate — Simulate and verify

Simulate a sequence script headlessly and report measured event code rates.

```bash
uv run --script xpm-seq.py validate 33k_35k.py --engine 0 --json
```

## Typical Workflow

```bash
# 1. Check feasibility
uv run --script xpm-seq.py ratecalc 33000 35000 --json

# 2. Generate script
uv run --script xpm-seq.py generate periodic \
  --rates 33000 35000 --descriptions "33kHz" "35kHz" -o 33k_35k.py --json

# 3. Validate
uv run --script xpm-seq.py validate 33k_35k.py --engine 0 --json

# 4. Deploy (on S3DF)
python seqprogram.py --seq 4:33k_35k.py --pv DAQ:NEH:XPM:2
```

## Development

```bash
# Install dev dependencies (pytest, numpy)
uv sync

# Run tests
uv run pytest
```
