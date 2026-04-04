"""CLI entry point for xpm-generate.

Wraps PeriodicGenerator and TrainGenerator to produce .py sequence
scripts compatible with seqprogram.py on S3DF.

Usage examples:
    xpm-generate periodic --rates 33000 35000 --descriptions "33kHz" "35kHz" -o output.py
    xpm-generate periodic --periods 28 26 --start 0 0 --descriptions "33kHz" "35kHz"
    xpm-generate train --train-spacing 910000 --bunch-spacing 1 --bunches-per-train 100 --description "burst" -o output.py
"""

import argparse
import json
import sys

from ..rates import hz_to_period, period_to_hz
from ..globals import TPGSEC


# The import line that generated scripts must use for S3DF compatibility
_PSDAQ_IMPORT = "from psdaq.seq.seq import *"


def _build_script(seqcodes, instr_lines):
    """Build a complete .py script string from seqcodes dict and instruction lines.

    The output uses 'from psdaq.seq.seq import *' so the script works
    with seqprogram.py on S3DF.
    """
    lines = []
    lines.append(_PSDAQ_IMPORT)
    lines.append("")
    lines.append(f"seqcodes = {seqcodes!r}")
    lines.append("")
    for line in instr_lines:
        lines.append(line)
    lines.append("")
    return "\n".join(lines)


def _do_periodic(args):
    """Handle the 'periodic' subcommand."""
    from ..periodicgenerator import PeriodicGenerator

    # Determine periods: either from --rates or --periods
    if args.rates and args.periods:
        print("Error: --rates and --periods are mutually exclusive.", file=sys.stderr)
        sys.exit(1)
    if not args.rates and not args.periods:
        print("Error: must specify --rates or --periods.", file=sys.stderr)
        sys.exit(1)

    if args.rates:
        periods = [hz_to_period(r) for r in args.rates]
    else:
        periods = args.periods

    # Default start offsets to all zeros
    if args.start:
        start = args.start
    else:
        start = [0] * len(periods)

    if len(start) != len(periods):
        print("Error: --start must have same number of values as rates/periods.",
              file=sys.stderr)
        sys.exit(1)

    if not args.descriptions or len(args.descriptions) != len(periods):
        print("Error: --descriptions must have same number of values as rates/periods.",
              file=sys.stderr)
        sys.exit(1)

    # Build seqcodes dict
    seqcodes = {i: desc for i, desc in enumerate(args.descriptions)}

    # Generate
    gen = PeriodicGenerator(
        period=periods,
        start=start,
        repeat=args.repeat,
        marker=args.marker,
        merge=args.merge,
        resync=not args.no_resync,
    )

    script = _build_script(seqcodes, gen.instr)

    # Write output
    if args.output:
        with open(args.output, "w") as f:
            f.write(script)
    else:
        print(script)

    # JSON summary to stderr
    if args.use_json:
        import numpy
        lcm_period = int(numpy.lcm.reduce(periods))
        actual_rates = [round(period_to_hz(p), 2) for p in periods]
        summary = {
            "generator": "periodic",
            "instruction_count": gen.ninstr,
            "periods": periods,
            "lcm_period": lcm_period,
            "actual_rates_hz": actual_rates,
            "descriptions": args.descriptions,
        }
        if args.output:
            summary["output_file"] = args.output
        json.dump(summary, sys.stderr, indent=2)
        sys.stderr.write("\n")


def _do_train(args):
    """Handle the 'train' subcommand."""
    from ..traingenerator import TrainGenerator

    # Build seqcodes dict (train generator uses a single event code 0)
    seqcodes = {0: args.description}

    gen = TrainGenerator(
        start_bucket=args.start_bucket,
        train_spacing=args.train_spacing,
        bunch_spacing=args.bunch_spacing,
        bunches_per_train=args.bunches_per_train,
        charge=args.charge,
        repeat=args.repeat,
        notify=args.notify,
    )

    script = _build_script(seqcodes, gen.instr)

    # Write output
    if args.output:
        with open(args.output, "w") as f:
            f.write(script)
    else:
        print(script)

    # JSON summary to stderr
    if args.use_json:
        summary = {
            "generator": "train",
            "instruction_count": len(gen.instr) - 1,  # exclude 'instrset = []'
            "train_spacing": args.train_spacing,
            "bunch_spacing": args.bunch_spacing,
            "bunches_per_train": args.bunches_per_train,
            "start_bucket": args.start_bucket,
            "repeat": args.repeat,
            "description": args.description,
        }
        if args.output:
            summary["output_file"] = args.output
        json.dump(summary, sys.stderr, indent=2)
        sys.stderr.write("\n")


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="xpm-generate",
        description="Generate XPM timing sequence scripts.",
    )
    subparsers = parser.add_subparsers(dest="command", help="Generator type")
    subparsers.required = True

    # --- periodic subcommand ---
    p_periodic = subparsers.add_parser(
        "periodic",
        help="Generate periodic sequences via PeriodicGenerator.",
    )
    rate_group = p_periodic.add_mutually_exclusive_group()
    rate_group.add_argument(
        "--rates", nargs="+", type=float, metavar="HZ",
        help="Target rates in Hz (converted to bucket periods).",
    )
    rate_group.add_argument(
        "--periods", nargs="+", type=int, metavar="PERIOD",
        help="Bucket periods directly.",
    )
    p_periodic.add_argument(
        "--start", nargs="+", type=int, default=None,
        help="Starting bucket offsets (default: all 0).",
    )
    p_periodic.add_argument(
        "--descriptions", nargs="+", type=str, required=True,
        help="Description for each event code.",
    )
    p_periodic.add_argument(
        "--repeat", type=int, default=-1,
        help="Number of repeats (-1 = infinite, default: -1).",
    )
    p_periodic.add_argument(
        "--marker", type=str, default=None,
        help="Sync marker (default: 910kH).",
    )
    p_periodic.add_argument(
        "--merge", action="store_true",
        help="Merge all triggers onto one event code.",
    )
    p_periodic.add_argument(
        "--no-resync", action="store_true",
        help="Disable resync marker at end of period.",
    )
    p_periodic.add_argument(
        "-o", "--output", type=str, default=None,
        help="Output file (default: stdout).",
    )
    p_periodic.add_argument(
        "--json", dest="use_json", action="store_true",
        help="Emit JSON summary to stderr.",
    )

    # --- train subcommand ---
    p_train = subparsers.add_parser(
        "train",
        help="Generate train sequences via TrainGenerator.",
    )
    p_train.add_argument(
        "--train-spacing", type=int, required=True,
        help="Buckets between start of each train.",
    )
    p_train.add_argument(
        "--bunch-spacing", type=int, required=True,
        help="Buckets between bunches within a train.",
    )
    p_train.add_argument(
        "--bunches-per-train", type=int, required=True,
        help="Number of bunches in each train.",
    )
    p_train.add_argument(
        "--start-bucket", type=int, default=0,
        help="Starting bucket for first train (default: 0).",
    )
    p_train.add_argument(
        "--charge", type=int, default=None,
        help="Bunch charge in pC (default: None = ControlRequest).",
    )
    p_train.add_argument(
        "--repeat", type=int, default=0,
        help="Number of repeats (0 = no repeat, -1 = infinite, default: 0).",
    )
    p_train.add_argument(
        "--notify", action="store_true",
        help="Assert SeqDone PV when repeats are finished.",
    )
    p_train.add_argument(
        "--description", type=str, required=True,
        help="Description for the event code.",
    )
    p_train.add_argument(
        "-o", "--output", type=str, default=None,
        help="Output file (default: stdout).",
    )
    p_train.add_argument(
        "--json", dest="use_json", action="store_true",
        help="Emit JSON summary to stderr.",
    )

    args = parser.parse_args(argv)

    if args.command == "periodic":
        _do_periodic(args)
    elif args.command == "train":
        _do_train(args)


if __name__ == "__main__":
    main()
