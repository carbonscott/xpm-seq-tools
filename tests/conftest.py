"""Load xpm-seq.py as the 'xpm_seq' module for all tests.

The hyphen in the filename blocks normal import, so we use importlib to load
it once and register it in sys.modules at collection time.
"""

import importlib.util
import sys
from pathlib import Path

_SCRIPT = Path(__file__).resolve().parent.parent / "xpm-seq.py"

spec = importlib.util.spec_from_file_location("xpm_seq", _SCRIPT)
mod = importlib.util.module_from_spec(spec)
sys.modules["xpm_seq"] = mod
spec.loader.exec_module(mod)
