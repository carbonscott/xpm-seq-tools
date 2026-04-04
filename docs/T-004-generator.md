# T-004: Generator CLI Handoff

## What Was Built

`xpm_seq/cli/generate.py` — A CLI wrapper around `PeriodicGenerator` and `TrainGenerator`
with two subcommands: `periodic` and `train`.

## How the Generators Work

Both `PeriodicGenerator` and `TrainGenerator` produce a `self.instr` attribute — a list of
Python source code strings. Each string is a statement like:
```python
'instrset.append( ControlRequest([0, 1]) )'
'instrset.append( Wait( marker="910kH", occ=26 ) )'
```

The first element is always `'instrset = []'`. When these lines are written to a file and
executed, they build up an `instrset` list of instruction objects.

## Output Format

Generated scripts contain:
1. `from psdaq.seq.seq import *` — uses the psdaq import (NOT `from xpm_seq.seq import *`)
   so the script is directly compatible with `seqprogram.py` on S3DF
2. `seqcodes = {0: 'desc0', 1: 'desc1'}` — maps event code bit indices to descriptions
3. The instruction list built by the generator's `self.instr` lines

## CLI Interface

### `xpm-generate periodic`

```
--rates 33000 35000          # Hz (mutually exclusive with --periods)
--periods 28 26              # bucket periods
--start 0 0                  # starting bucket offsets (default: all 0)
--descriptions "33kHz" "35kHz"  # required, one per rate/period
--repeat -1                  # -1 = infinite (default)
--marker "910kH"             # sync marker (default)
--merge                      # merge triggers onto one code
--no-resync                  # disable resync marker
-o output.py                 # output file (default: stdout)
--json                       # emit JSON summary to stderr
```

`--rates` converts Hz to bucket periods via `hz_to_period()` from `rates.py`.
`--periods` passes periods directly to the generator.

### `xpm-generate train`

```
--train-spacing 910000       # buckets between trains (required)
--bunch-spacing 1            # buckets between bunches (required)
--bunches-per-train 100      # bunches per train (required)
--start-bucket 0             # starting bucket (default: 0)
--charge N                   # bunch charge in pC (default: None = ControlRequest)
--repeat 0                   # repeats (0 = no repeat, -1 = infinite)
--notify                     # assert SeqDone PV when done
--description "burst"        # description for event code 0 (required)
-o output.py
--json
```

## JSON Summary (--json)

Emitted to **stderr** so stdout remains clean for the script itself.

Periodic example:
```json
{
  "generator": "periodic",
  "instruction_count": 53,
  "periods": [28, 26],
  "lcm_period": 364,
  "actual_rates_hz": [33163.27, 35714.29],
  "descriptions": ["33kHz", "35kHz"],
  "output_file": "output.py"
}
```

## Key Design Decisions

1. **psdaq import in output** — Generated scripts use `from psdaq.seq.seq import *` so they
   work with `seqprogram.py` on S3DF without modification. The validator handles the mismatch
   by doing import replacement at load time.

2. **`--rates` does Hz-to-period conversion** — Uses `hz_to_period()` from `rates.py` which
   rounds `BASE_RATE_HZ / rate_hz` to the nearest integer period. This means 35000 Hz maps
   to period 27 (actual 34391 Hz), not period 26 (actual 35714 Hz). Users wanting exact
   period 26 should use `--periods 26` directly.

3. **Generators print to stdout** — The `PeriodicGenerator` class prints diagnostic comments
   (e.g., `# period 364  args.period [28, 26]`) to stdout during construction. These appear
   in the output but are harmless Python comments.

## How to Verify

```bash
# Generate with periods
python3.9 -m xpm_seq.cli.generate periodic --periods 28 26 --start 0 0 \
    --descriptions "33kHz" "35kHz" -o /tmp/test.py

# Generate with Hz rates
python3.9 -m xpm_seq.cli.generate periodic --rates 33000 35000 \
    --descriptions "33kHz" "35kHz" --json -o /tmp/test.py

# Generate train
python3.9 -m xpm_seq.cli.generate train --train-spacing 910000 \
    --bunch-spacing 1 --bunches-per-train 100 --description "burst"
```
