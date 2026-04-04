"""Roundtrip tests: generate -> simulate -> verify rates match expectations."""

import os
import tempfile

from xpm_seq.cli.generate import _build_script
from xpm_seq.globals import TPGSEC
from xpm_seq.periodicgenerator import PeriodicGenerator
from xpm_seq.rates import hz_to_period, period_to_hz
from xpm_seq.seq import preproc
from xpm_seq.simulator import HeadlessSimulator, load_script
from xpm_seq.traingenerator import TrainGenerator


def _roundtrip_periodic(periods, starts=None):
    """Generate a periodic script, write to temp file, load & simulate."""
    if starts is None:
        starts = [0] * len(periods)
    gen = PeriodicGenerator(period=periods, start=starts, resync=False)
    seqcodes = {i: f"rate_{i}" for i in range(len(periods))}
    script = _build_script(seqcodes, gen.instr)

    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(script)
        path = f.name

    try:
        instrset, loaded_seqcodes = load_script(path)
        expanded = preproc(instrset)
        events = HeadlessSimulator.simulate(expanded, 0, TPGSEC)
        return gen, instrset, expanded, events
    finally:
        os.unlink(path)


def test_roundtrip_33k_35k():
    """Generate 33k/35k, simulate, verify counts = TPGSEC/period."""
    gen, instrset, expanded, events = _roundtrip_periodic([28, 26])
    assert len(events[0]) == TPGSEC // 28  # 32500
    assert len(events[1]) == TPGSEC // 26  # 35000


def test_roundtrip_single_rate_10k():
    """Single rate at period 91 -> 10000 fires."""
    _, _, _, events = _roundtrip_periodic([91])
    assert len(events[0]) == TPGSEC // 91  # 10000


def test_roundtrip_rates_to_periods():
    """Use hz_to_period to convert rates, then verify simulation counts.

    hz_to_period(35000) = 27, which does not divide 910000 evenly,
    so the count may be floor(910000/27) or floor(910000/27)+1 depending
    on alignment. We check that the count is within 1 of the expected value.
    """
    target_rates = [33000, 35000]
    periods = [hz_to_period(r) for r in target_rates]
    _, _, _, events = _roundtrip_periodic(periods)

    for i, period in enumerate(periods):
        expected_count = TPGSEC // period
        assert abs(len(events[i]) - expected_count) <= 1


def test_roundtrip_three_rates():
    """Three simultaneous rates."""
    periods = [28, 26, 91]  # ~33k, ~35k, ~10k
    _, _, _, events = _roundtrip_periodic(periods)
    for i, p in enumerate(periods):
        assert len(events[i]) == TPGSEC // p


def test_roundtrip_train():
    """Generate a train script, load, simulate, verify event count."""
    gen = TrainGenerator(
        train_spacing=910000, bunch_spacing=1,
        bunches_per_train=100, charge=None, repeat=-1,
    )
    seqcodes = {0: "burst"}
    script = _build_script(seqcodes, gen.instr)

    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(script)
        path = f.name

    try:
        instrset, _ = load_script(path)
        expanded = preproc(instrset)
        events = HeadlessSimulator.simulate(expanded, 0, TPGSEC)
        # Just verify it produces events and is deterministic
        assert 0 in events
        assert len(events[0]) == 199
    finally:
        os.unlink(path)


def test_roundtrip_instruction_count_preserved():
    """Instruction count after load should match generator's count."""
    gen, instrset, expanded, _ = _roundtrip_periodic([28, 26])
    assert len(instrset) == gen.ninstr


def test_roundtrip_with_start_offsets():
    """Nonzero start offsets should still produce correct total counts."""
    # Period 28 starting at bucket 5, period 26 starting at bucket 10
    _, _, _, events = _roundtrip_periodic([28, 26], starts=[5, 10])
    # Counts should still be TPGSEC/period because the LCM period repeats
    assert len(events[0]) == TPGSEC // 28
    assert len(events[1]) == TPGSEC // 26
