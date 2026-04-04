"""Rate math utilities for XPM timing sequences.

Provides Hz-to-bucket-period conversion, sub-harmonic enumeration,
and nearest-exact-rate lookup based on the 910,000 bucket / 0.98 second
LCLS-II timing framework.
"""

from .globals import TPGSEC

# The LCLS-II accelerator produces TPGSEC (910,000) buckets in 0.98 seconds.
FRAME_PERIOD_SEC = 0.98
BASE_RATE_HZ = TPGSEC / FRAME_PERIOD_SEC  # ~928571.43 Hz


def all_subharmonics():
    """Return all divisors of TPGSEC (910,000), sorted ascending.

    910,000 = 2^4 * 5^4 * 7 * 13, which yields exactly 100 divisors.
    Each divisor is a valid bucket period for an exact sub-harmonic rate.
    """
    divisors = sorted(d for d in range(1, TPGSEC + 1) if TPGSEC % d == 0)
    return divisors


def hz_to_period(rate_hz):
    """Convert a desired rate in Hz to the nearest integer bucket period.

    period = round(BASE_RATE_HZ / rate_hz)
    """
    return round(BASE_RATE_HZ / rate_hz)


def period_to_hz(period):
    """Convert a bucket period to the actual rate in Hz.

    actual_hz = BASE_RATE_HZ / period
    """
    return BASE_RATE_HZ / period


def nearest_exact(rate_hz, count=5):
    """Find the *count* closest exact sub-harmonic rates to a target Hz.

    Returns a list of dicts sorted by absolute error, each containing:
      - period: the bucket period (divisor of 910,000)
      - rate_hz: actual rate in Hz
      - error_pct: percentage error vs the requested rate
    """
    subharmonics = all_subharmonics()
    candidates = []
    for period in subharmonics:
        actual_hz = period_to_hz(period)
        error_pct = (actual_hz - rate_hz) / rate_hz * 100
        candidates.append({
            "period": period,
            "rate_hz": actual_hz,
            "error_pct": error_pct,
        })
    candidates.sort(key=lambda c: abs(c["error_pct"]))
    return candidates[:count]
