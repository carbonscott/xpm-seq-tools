"""Integration tests for xpm-seq skill test problems.

Runs the CLI (uv run --script xpm-seq.py) end-to-end with real-world
scenarios derived from Matt Weaver's confluence documentation.
"""

import json
import os
import subprocess
import tempfile
from pathlib import Path

_SCRIPT = str(Path(__file__).resolve().parent.parent / "xpm-seq.py")
_BASE_CMD = ["uv", "run", "--script", _SCRIPT]


def _run(cmd):
    """Run a CLI command and return CompletedProcess."""
    return subprocess.run(cmd, capture_output=True, text=True)


def _ratecalc_json(*args):
    """Run xpm-seq ratecalc with --json and return parsed JSON from stdout."""
    result = _run([*_BASE_CMD, "ratecalc", *args, "--json"])
    assert result.returncode == 0, f"ratecalc failed: {result.stderr}"
    return json.loads(result.stdout)


def _generate_and_validate(gen_args, engine=0):
    """Generate a script to a temp file, validate it, return both JSON outputs.

    Returns (generate_json, validate_json, script_path).
    generate_json comes from stderr (where --json emits the summary).
    """
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".py", delete=False
    ) as f:
        outpath = f.name

    try:
        gen_result = _run([*_BASE_CMD, "generate", *gen_args, "-o", outpath, "--json"])
        assert gen_result.returncode == 0, (
            f"generate failed: {gen_result.stderr}"
        )
        gen_json = json.loads(gen_result.stderr)

        val_result = _run([
            *_BASE_CMD, "validate", outpath, "--engine", str(engine), "--json",
        ])
        assert val_result.returncode == 0, (
            f"validate failed: {val_result.stderr}"
        )
        val_json = json.loads(val_result.stdout)

        return gen_json, val_json, outpath
    finally:
        if os.path.exists(outpath):
            os.unlink(outpath)


# --- P1: 33 kHz + 35 kHz Periodic (Happy Path) ---

class TestP1_33k_35k:
    """Canonical example from XPM Sequence Programming doc."""

    def test_ratecalc(self):
        data = _ratecalc_json("33000", "35000")
        rates = data["rates"]
        assert len(rates) == 2

        r33k = rates[0]
        assert r33k["period"] == 28
        assert r33k["exact_subharmonic"] is True
        assert abs(r33k["actual_rate_hz"] - 33163.27) < 1.0

        # 35000 Hz -> period 27 (nearest integer), which is NOT exact
        r35k = rates[1]
        assert r35k["period"] == 27
        assert r35k["exact_subharmonic"] is False

    def test_generate_and_validate(self):
        # Use exact sub-harmonic periods directly (28 and 26) as the doc example does
        gen_json, val_json, _ = _generate_and_validate([
            "periodic", "--periods", "28", "26",
            "--descriptions", "33kHz", "35kHz",
        ])

        assert gen_json["generator"] == "periodic"
        assert gen_json["periods"] == [28, 26]
        assert gen_json["instruction_count"] < 2048

        assert val_json["valid"] is True
        codes = val_json["event_codes"]
        assert abs(codes["0"]["rate_hz"] - 33163.27) < 1.0
        assert abs(codes["1"]["rate_hz"] - 35714.29) < 1.0


# --- P2: 10 Hz + 5 Hz with Bucket Offsets ---

class TestP2_10hz_5hz_offset:
    """Large-period example from XPM Sequence Programming doc.

    The doc states this produces exactly 6 instructions.
    """

    def test_generate_instruction_count(self):
        gen_json, val_json, _ = _generate_and_validate([
            "periodic", "--periods", "91000", "182000",
            "--start", "10000", "10000",
            "--descriptions", "10Hz off 10k", "5Hz off 10k",
        ])

        assert gen_json["periods"] == [91000, 182000]
        assert gen_json["instruction_count"] == 6
        assert val_json["valid"] is True


# --- P3: 30 kHz (Non-Exact Rate) ---

class TestP3_30k_non_exact:
    """30 kHz is not an exact sub-harmonic of 910,000."""

    def test_ratecalc_warns(self):
        data = _ratecalc_json("30000")
        rate = data["rates"][0]

        # 30 kHz maps to period 31 (round(928571.43/30000) = 31)
        # 910000 % 31 != 0, so not exact
        assert rate["exact_subharmonic"] is False
        assert rate["error_pct"] != 0.0


# --- P4: Rate Range Query (1 kHz - 10 kHz) ---

class TestP4_rate_range:
    """List all sub-harmonics and filter to 1-10 kHz range."""

    def test_list_rates_in_range(self):
        data = _ratecalc_json("--list")
        subs = data["subharmonics"]

        in_range = [
            s for s in subs if 1000 <= s["rate_hz"] <= 10000
        ]

        # Should be roughly 20 rates in this range
        assert len(in_range) >= 15
        assert len(in_range) <= 30

        # Verify known rates exist
        periods_in_range = {s["period"] for s in in_range}
        assert 910 in periods_in_range   # ~1,020 Hz
        assert 700 in periods_in_range   # ~1,327 Hz
        assert 100 in periods_in_range   # ~9,286 Hz


# --- P6: Four Rates on One Engine ---

class TestP6_four_rates:
    """Four exact sub-harmonic rates on one engine.

    Uses periods 91, 182, 364, 910 (all divisors of 910,000) which have
    LCM=1820 — producing a manageable instruction count. These correspond
    to ~10.2 kHz, ~5.1 kHz, ~2.55 kHz, ~1.02 kHz.
    """

    def test_ratecalc(self):
        for period in [91, 182, 364, 910]:
            data = _ratecalc_json("--period", str(period))
            p = data["periods"][0]
            assert p["period"] == period
            assert p["exact_subharmonic"] is True

    def test_generate_and_validate(self):
        gen_json, val_json, _ = _generate_and_validate([
            "periodic", "--periods", "91", "182", "364", "910",
            "--descriptions", "10kHz", "5kHz", "2.5kHz", "1kHz",
        ])

        assert gen_json["generator"] == "periodic"
        assert gen_json["periods"] == [91, 182, 364, 910]
        assert gen_json["instruction_count"] < 2048

        assert val_json["valid"] is True
        codes = val_json["event_codes"]
        assert len(codes) == 4


# --- P8: 100-Bunch Burst Train ---

class TestP8_burst_train:
    """100-bunch burst trains repeating every 910,000 buckets (~1 Hz)."""

    def test_generate_and_validate(self):
        gen_json, val_json, _ = _generate_and_validate([
            "train",
            "--train-spacing", "910000",
            "--bunch-spacing", "1",
            "--bunches-per-train", "100",
            "--description", "burst 100x1",
        ])

        assert gen_json["generator"] == "train"
        assert gen_json["train_spacing"] == 910000
        assert gen_json["bunch_spacing"] == 1
        assert gen_json["bunches_per_train"] == 100

        assert val_json["valid"] is True
        assert val_json["instruction_count"] < 2048
