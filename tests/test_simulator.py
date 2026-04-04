"""Tests for xpm_seq.simulator — headless simulation of golden reference scripts."""

import os

import pytest

from xpm_seq.globals import TPGSEC
from xpm_seq.seq import preproc
from xpm_seq.simulator import Engine, HeadlessSimulator, load_script

GOLDEN_DIR = os.path.join(os.path.dirname(__file__), "golden")


def _simulate_golden(filename, stop_frame=TPGSEC):
    """Load a golden script, preproc, simulate, return events dict."""
    path = os.path.join(GOLDEN_DIR, filename)
    instrset, seqcodes = load_script(path)
    expanded = preproc(instrset)
    events = HeadlessSimulator.simulate(expanded, 0, stop_frame)
    return instrset, expanded, seqcodes, events


# --- Engine ---

def test_engine_initial_state():
    e = Engine()
    assert e.frame == 0
    assert e.instr == 0
    assert e.request == 0
    assert e.done is False
    assert e.returnaddr is None
    assert len(e.ccnt) == 4


# --- 33k_35k golden script ---

def test_33k_35k_instruction_count():
    instrset, expanded, _, _ = _simulate_golden("33k_35k.py")
    assert len(instrset) == 53
    assert len(expanded) == 53  # no macros to expand (Wait -> FixedRateSync 1:1)


def test_33k_35k_event_counts():
    """Code 0 fires 910000/28 = 32500 times, code 1 fires 910000/26 = 35000 times."""
    _, _, _, events = _simulate_golden("33k_35k.py")
    assert len(events[0]) == 32500
    assert len(events[1]) == 35000


def test_33k_35k_seqcodes():
    _, _, seqcodes, _ = _simulate_golden("33k_35k.py")
    assert seqcodes[0] == "33kHz"
    assert seqcodes[1] == "35kHz"


# --- single_rate golden script ---

def test_single_rate_instruction_count():
    instrset, expanded, _, _ = _simulate_golden("single_rate.py")
    assert len(instrset) == 3
    assert len(expanded) == 3


def test_single_rate_event_count():
    """Period 91: 910000/91 = 10000 fires."""
    _, _, _, events = _simulate_golden("single_rate.py")
    assert len(events[0]) == 10000


# --- burst golden script ---

def test_burst_instruction_count():
    instrset, expanded, _, _ = _simulate_golden("burst.py")
    assert len(instrset) == 8
    assert len(expanded) == 8


def test_burst_event_count():
    """100 bunches per train, repeating; verify count is deterministic."""
    _, _, _, events = _simulate_golden("burst.py")
    assert len(events[0]) == 199


# --- train golden script ---

def test_train_instruction_count():
    instrset, expanded, _, _ = _simulate_golden("train.py")
    assert len(instrset) == 10
    assert len(expanded) == 10


def test_train_event_count():
    """50 bunches x finite repeats; verify deterministic count."""
    _, _, _, events = _simulate_golden("train.py")
    assert len(events[0]) == 990


# --- load_script import replacement ---

def test_load_script_replaces_psdaq_import():
    """load_script should handle scripts with 'from psdaq.seq.seq import *'."""
    path = os.path.join(GOLDEN_DIR, "33k_35k.py")
    with open(path) as f:
        content = f.read()
    # Golden scripts use psdaq import (S3DF compatible)
    assert "from psdaq.seq.seq import *" in content
    # But load_script should still load them
    instrset, seqcodes = load_script(path)
    assert len(instrset) > 0


# --- Edge case: simulation safety cap ---

def test_simulate_empty_instrset():
    events = HeadlessSimulator.simulate([], 0, 100)
    assert events == {}


# --- Macro expansion edge case ---

def test_macro_expansion_large_occ():
    """Wait with occ > 4095 should expand into FixedRateSync + Branch.conditional."""
    from xpm_seq.seq import Wait, FixedRateSync, Branch
    instrset = [
        Wait(marker="910kH", occ=5000),
        Branch.unconditional(0),
    ]
    expanded = preproc(instrset)
    # 5000 = 1*4095 + 905, so expansion is:
    # FixedRateSync(occ=4095), FixedRateSync(occ=905), Branch.unconditional(0)
    # (no conditional branch because n < 3)
    assert len(expanded) == 3
    assert isinstance(expanded[0], FixedRateSync)
    assert isinstance(expanded[1], FixedRateSync)


# --- Counter conflict validation ---

def test_overlapping_counters_detected():
    """Overlapping conditional branches on the same counter should be caught."""
    from xpm_seq.seq import ControlRequest, FixedRateSync, Branch
    from xpm_seq.cli.validate import _validate_counters

    # Create instructions with overlapping loops on counter 0:
    # Line 0: ControlRequest
    # Line 1: FixedRateSync
    # Line 2: Branch.conditional(0, counter=0, value=5) -- loop [0..2]
    # Line 3: ControlRequest
    # Line 4: Branch.conditional(1, counter=0, value=3) -- loop [1..4], overlaps with [0..2]
    instrset = [
        ControlRequest([0]),               # 0
        FixedRateSync(marker=6, occ=10),   # 1
        Branch.conditional(0, 0, 5),       # 2
        ControlRequest([0]),               # 3
        Branch.conditional(1, 0, 3),       # 4
    ]
    warnings = _validate_counters(instrset, "test")
    assert len(warnings) > 0
    assert "CC 0" in warnings[0]
