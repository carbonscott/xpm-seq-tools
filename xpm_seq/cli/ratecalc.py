"""CLI entry point for xpm-ratecalc.

Converts Hz to bucket periods, shows achievable rates, and checks
feasibility for XPM timing sequences.

Usage examples:
    xpm-ratecalc 33000 35000
    xpm-ratecalc 33000 35000 --json
    xpm-ratecalc --period 28
    xpm-ratecalc --list
"""

import argparse
import json
import sys

from ..rates import (
    BASE_RATE_HZ,
    FRAME_PERIOD_SEC,
    all_subharmonics,
    hz_to_period,
    nearest_exact,
    period_to_hz,
)
from ..globals import TPGSEC


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="xpm-ratecalc",
        description="XPM timing rate calculator. Convert Hz to bucket periods "
                    "and enumerate exact sub-harmonic rates.",
    )
    parser.add_argument(
        "rates", nargs="*", type=float, metavar="RATE_HZ",
        help="One or more target rates in Hz to look up.",
    )
    parser.add_argument(
        "--period", type=int, action="append", default=None,
        help="Reverse lookup: convert a bucket period to Hz. May be repeated.",
    )
    parser.add_argument(
        "--list", action="store_true",
        help="Show all 100 exact sub-harmonic rates.",
    )
    parser.add_argument(
        "--json", dest="use_json", action="store_true",
        help="Output structured JSON.",
    )

    args = parser.parse_args(argv)

    # Must specify at least one action
    if not args.rates and not args.period and not args.list:
        parser.print_help()
        sys.exit(1)

    results = {}

    # --- Rate lookups ---
    if args.rates:
        rate_results = []
        for rate_hz in args.rates:
            period = hz_to_period(rate_hz)
            actual_hz = period_to_hz(period)
            error_pct = (actual_hz - rate_hz) / rate_hz * 100
            is_exact = TPGSEC % period == 0
            entry = {
                "requested_hz": rate_hz,
                "period": period,
                "actual_rate_hz": round(actual_hz, 2),
                "error_pct": round(error_pct, 4),
                "exact_subharmonic": is_exact,
            }
            rate_results.append(entry)
        results["rates"] = rate_results

    # --- Period reverse lookups ---
    if args.period:
        period_results = []
        for period in args.period:
            actual_hz = period_to_hz(period)
            is_exact = TPGSEC % period == 0
            entry = {
                "period": period,
                "actual_rate_hz": round(actual_hz, 2),
                "exact_subharmonic": is_exact,
            }
            period_results.append(entry)
        results["periods"] = period_results

    # --- List all sub-harmonics ---
    if args.list:
        subharmonics = all_subharmonics()
        sub_list = []
        for period in subharmonics:
            actual_hz = period_to_hz(period)
            sub_list.append({
                "period": period,
                "rate_hz": round(actual_hz, 2),
            })
        results["subharmonics"] = sub_list

    # --- Output ---
    if args.use_json:
        json.dump(results, sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        _print_human(results)


def _print_human(results):
    """Print results in a human-readable table format."""
    if "rates" in results:
        print(f"{'Requested Hz':>14s}  {'Period':>6s}  {'Actual Hz':>12s}  {'Error %':>8s}  {'Exact':>5s}")
        print("-" * 52)
        for r in results["rates"]:
            exact_str = "yes" if r["exact_subharmonic"] else "no"
            print(f"{r['requested_hz']:14.1f}  {r['period']:6d}  {r['actual_rate_hz']:12.2f}  {r['error_pct']:+8.4f}  {exact_str:>5s}")
        print()

    if "periods" in results:
        print(f"{'Period':>6s}  {'Actual Hz':>12s}  {'Exact':>5s}")
        print("-" * 28)
        for r in results["periods"]:
            exact_str = "yes" if r["exact_subharmonic"] else "no"
            print(f"{r['period']:6d}  {r['actual_rate_hz']:12.2f}  {exact_str:>5s}")
        print()

    if "subharmonics" in results:
        print(f"All {len(results['subharmonics'])} exact sub-harmonic rates of {TPGSEC} buckets / {FRAME_PERIOD_SEC}s:")
        print(f"{'Period':>8s}  {'Rate Hz':>12s}")
        print("-" * 23)
        for s in results["subharmonics"]:
            print(f"{s['period']:8d}  {s['rate_hz']:12.2f}")
        print()


if __name__ == "__main__":
    main()
