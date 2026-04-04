# T-002: Headless Simulator — Handoff

## What was built

`xpm_seq/simulator.py` — a headless simulation engine that runs XPM timing
sequences without PyQt5 or hardware. It contains three components:

1. **`Engine` class** — simulation state container
2. **`HeadlessSimulator` class** — runs the simulation loop
3. **`load_script()` function** — loads `.py` sequence scripts for local execution

## How the Engine class works

The `Engine` holds all mutable state that instructions read and write:

| Field        | Type       | Purpose |
|-------------|-----------|---------|
| `frame`     | int       | Current bucket/frame counter. Advances when sync instructions execute. |
| `request`   | int       | Event code bitmask. Set by `ControlRequest`/`BeamRequest`, cleared by sync instructions. |
| `instr`     | int       | Instruction pointer — index into the instruction list. |
| `ccnt`      | list[int] | 4 conditional counters (0–3). Used by `Branch.conditional` for loops. |
| `done`      | bool      | Set `True` when a `Branch.unconditional` branches to itself (sequence complete). |
| `returnaddr`| int/None  | Saved return address for `Call`/`Return` subroutine instructions. |
| `modes`     | int       | Bitmask: bit 0 = FixedRateSync used, bit 1 = ACRateSync used. |

## How the simulation loop works

`HeadlessSimulator.simulate(instrset, start_frame, stop_frame)`:

1. Creates a fresh `Engine` with `frame = start_frame`
2. On each iteration:
   - Saves `old_frame` (needed because sync instructions advance `frame`)
   - Calls `instrset[engine.instr].execute(engine)` — the instruction modifies engine state
   - If `engine.request != 0`, records which bits fired at `old_frame`
3. Stops when `engine.frame >= stop_frame` or `engine.done` is set
4. Returns `{bit_index: [list_of_frame_numbers]}`

### What execute() does on each instruction type

| Instruction | Effect on Engine |
|------------|-----------------|
| `FixedRateSync(marker, occ)` | Advances `frame` to the next multiple of `intv * occ`. Clears `request`. Increments `instr`. |
| `ACRateSync(tsm, marker, occ)` | Advances `frame` to the next AC-aligned frame matching the timeslot mask. Clears `request`. |
| `ControlRequest([bits])` | Sets `request` to bitmask of the listed bits. Increments `instr`. |
| `BeamRequest(charge)` | Sets `request` to `(charge << 16) | 1`. Increments `instr`. |
| `Branch.unconditional(line)` | Sets `instr = line`. If `line == current instr`, sets `done = True`. |
| `Branch.conditional(line, ctr, val)` | If `ccnt[ctr] == val`: resets counter, increments `instr`. Else: jumps to `line`, increments counter. |
| `CheckPoint()` | Increments `instr` (no-op in headless mode). |
| `Call(line)` | Saves return address, jumps to `line`. |
| `Return()` | Jumps to saved `returnaddr`. |

## Event code counting

After each instruction executes, if `engine.request != 0`, we decompose the
bitmask into individual bits. Each set bit represents an event code (0–3 within
the engine, mapped to 256+ globally). We record the frame number for each bit.

The count of frames per bit gives the number of times that event code fired
during the simulation window. Dividing by the window duration (0.98 seconds for
one full cycle) gives the rate in Hz.

## Script loading

`load_script(path)` reads a `.py` sequence script and:

1. Replaces `from psdaq.seq.seq import *` with `from xpm_seq.seq import *`
   so the script uses the vendored modules instead of requiring the full psdaq
   installation.
2. Executes the script via `exec(compile(...))` into a config dict, extracting
   `instrset` and `seqcodes`.
3. Scripts with `from xpm_seq.seq import *` also work (no replacement needed).

**Important:** The returned `instrset` is raw — callers must run `preproc(instrset)`
before simulation to expand `Wait`/`WaitA` macros.

## Verification

```python
from xpm_seq.periodicgenerator import PeriodicGenerator
from xpm_seq.seq import preproc
from xpm_seq.simulator import HeadlessSimulator

gen = PeriodicGenerator(period=[28, 26], start=[0, 0])
exec('\n'.join(gen.instr))  # creates instrset
processed = preproc(instrset)
events = HeadlessSimulator.simulate(processed, stop_frame=910000)
# bit 0: 32500 events (33163 Hz) — 910000/28
# bit 1: 35000 events (35714 Hz) — 910000/26
```
