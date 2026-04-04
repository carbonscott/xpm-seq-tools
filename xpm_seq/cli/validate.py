"""CLI entry point for xpm-validate.

Loads a sequence script, simulates it headlessly, and reports
measured event code rates.

Usage examples:
    xpm-validate script.py
    xpm-validate script.py --time 0 0.98 --engine 0 --json
"""

import argparse
import json
import sys

from ..globals import TPGSEC
from ..seq import preproc, Instruction, Branch
from ..simulator import HeadlessSimulator, load_script


# Base rate: 910000 buckets in 0.98 seconds
_BASE_RATE_HZ = TPGSEC / 0.98


def _validate_counters(instrset, filename):
    """Check for conditional counter conflicts in the instruction set.

    Returns a list of warning strings (empty if no issues).
    Mirrors the logic in seq.py validate().
    """
    warnings = []

    # Accumulate branch statement source and targets per counter
    d = {cc: [] for cc in range(Instruction.maxcc)}
    for line, instr in enumerate(instrset):
        if instr.args[0] == Branch.opcode and len(instr.args) > 2:
            cc = instr.args[2]
            addr = instr.args[1]
            d[cc].append([addr, line])

    # Check for overlapping loops on the same conditional counter
    for cc in range(Instruction.maxcc):
        for r in d[cc]:
            addr = r[0]
            for s in d[cc]:
                if addr > s[0] and addr < s[1]:
                    warnings.append(
                        f"CC {cc} found in overlapping loops {r} {s}"
                    )

    return warnings


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="xpm-validate",
        description="Validate an XPM timing sequence script via headless simulation.",
    )
    parser.add_argument(
        "script", type=str,
        help="Path to the .py sequence script to validate.",
    )
    parser.add_argument(
        "--time", nargs=2, type=float, default=[0, 0.98], metavar=("START", "STOP"),
        help="Simulation window in seconds (default: 0 0.98).",
    )
    parser.add_argument(
        "--engine", type=int, default=0,
        help="Engine number for event code offset (default: 0).",
    )
    parser.add_argument(
        "--json", dest="use_json", action="store_true",
        help="Output results as JSON.",
    )

    args = parser.parse_args(argv)

    # Load the script
    try:
        instrset, seqcodes = load_script(args.script)
    except Exception as e:
        print(f"Error loading script: {e}", file=sys.stderr)
        sys.exit(1)

    # Run preproc to expand Wait/WaitA macros
    expanded = preproc(instrset)

    # Check instruction count
    instr_count = len(expanded)
    instr_limit = 2048
    warnings = []
    if instr_count > instr_limit:
        warnings.append(
            f"Instruction count {instr_count} exceeds limit {instr_limit}"
        )

    # Validate conditional counter usage
    counter_warnings = _validate_counters(expanded, args.script)
    warnings.extend(counter_warnings)

    # Convert time to frames
    start_sec, stop_sec = args.time
    start_frame = int(start_sec * TPGSEC / 0.98)
    stop_frame = int(stop_sec * TPGSEC / 0.98)

    # Simulate
    events = HeadlessSimulator.simulate(expanded, start_frame, stop_frame)

    # Compute rates
    sim_duration_sec = stop_sec - start_sec
    event_code_base = 256 + args.engine * 4

    # Build results
    event_results = {}
    for bit in sorted(events.keys()):
        count = len(events[bit])
        rate_hz = round(count / sim_duration_sec, 2) if sim_duration_sec > 0 else 0
        desc = seqcodes.get(bit, "")
        event_results[bit] = {
            "count": count,
            "rate_hz": rate_hz,
            "description": desc,
            "event_code": event_code_base + bit,
        }

    valid = len(warnings) == 0

    if args.use_json:
        output = {
            "script": args.script,
            "instruction_count": instr_count,
            "instruction_limit": instr_limit,
            "simulation_time_sec": sim_duration_sec,
            "event_codes": {str(bit): info for bit, info in event_results.items()},
            "warnings": warnings,
            "valid": valid,
        }
        json.dump(output, sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        # Human-readable table
        print(f"Script: {args.script}")
        print(f"Instructions: {instr_count} / {instr_limit}")
        print(f"Simulation: {start_sec}s - {stop_sec}s ({sim_duration_sec}s)")
        print()

        if event_results:
            # Header
            print(f"{'Bit':>4}  {'EvtCode':>7}  {'Count':>8}  {'Rate (Hz)':>12}  Description")
            print(f"{'---':>4}  {'-------':>7}  {'-----':>8}  {'---------':>12}  -----------")
            for bit, info in event_results.items():
                print(
                    f"{bit:>4}  {info['event_code']:>7}  "
                    f"{info['count']:>8}  {info['rate_hz']:>12.2f}  "
                    f"{info['description']}"
                )
        else:
            print("No event codes fired during simulation window.")

        print()
        if warnings:
            print("Warnings:")
            for w in warnings:
                print(f"  - {w}")
            print()

        print(f"Valid: {'YES' if valid else 'NO'}")


if __name__ == "__main__":
    main()
