"""Tests for xpm_seq.rates — sub-harmonic enumeration and Hz/period conversion."""

import math

from xpm_seq.rates import (
    BASE_RATE_HZ,
    FRAME_PERIOD_SEC,
    all_subharmonics,
    hz_to_period,
    nearest_exact,
    period_to_hz,
)
from xpm_seq.globals import TPGSEC


# --- all_subharmonics ---

def test_subharmonics_count():
    """910000 = 2^4 * 5^4 * 7 * 13 => exactly 100 divisors."""
    divs = all_subharmonics()
    assert len(divs) == 100


def test_subharmonics_sorted():
    divs = all_subharmonics()
    assert divs == sorted(divs)


def test_subharmonics_first_and_last():
    divs = all_subharmonics()
    assert divs[0] == 1
    assert divs[-1] == TPGSEC


def test_subharmonics_all_divide_tpgsec():
    for d in all_subharmonics():
        assert TPGSEC % d == 0


# --- hz_to_period / period_to_hz ---

def test_hz_to_period_33kHz():
    assert hz_to_period(33000) == 28


def test_hz_to_period_35kHz():
    assert hz_to_period(35000) == 27


def test_period_to_hz_28():
    actual = period_to_hz(28)
    assert abs(actual - 33163.27) < 0.01


def test_period_to_hz_1():
    """Period 1 = the base rate."""
    assert period_to_hz(1) == BASE_RATE_HZ


def test_roundtrip_period():
    """hz_to_period(period_to_hz(p)) should return p for exact sub-harmonics."""
    for p in all_subharmonics():
        actual_hz = period_to_hz(p)
        assert hz_to_period(actual_hz) == p


# --- nearest_exact ---

def test_nearest_exact_returns_count():
    results = nearest_exact(33000, count=5)
    assert len(results) == 5


def test_nearest_exact_sorted_by_error():
    results = nearest_exact(33000, count=10)
    errors = [abs(r["error_pct"]) for r in results]
    assert errors == sorted(errors)


def test_nearest_exact_all_are_subharmonics():
    divs = set(all_subharmonics())
    for r in nearest_exact(33000, count=10):
        assert r["period"] in divs


def test_nearest_exact_33kHz_best():
    results = nearest_exact(33000, count=1)
    assert results[0]["period"] == 28


# --- LCM calculation (used by generator, verified here) ---

def test_lcm_of_two_periods():
    import numpy
    lcm = int(numpy.lcm(28, 26))
    assert lcm == 364


def test_lcm_of_subharmonic_periods():
    """LCM of exact sub-harmonic periods must divide TPGSEC."""
    import numpy
    # Both 28 and 26 divide 910000
    assert TPGSEC % 28 == 0
    assert TPGSEC % 26 == 0
    lcm = int(numpy.lcm(28, 26))
    assert TPGSEC % lcm == 0


# --- Constants ---

def test_tpgsec():
    assert TPGSEC == 910000


def test_base_rate():
    expected = TPGSEC / FRAME_PERIOD_SEC
    assert BASE_RATE_HZ == expected


def test_frame_period():
    assert FRAME_PERIOD_SEC == 0.98
