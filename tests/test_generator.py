"""Tests for xpm_seq generators — PeriodicGenerator and TrainGenerator."""

from xpm_seq.periodicgenerator import PeriodicGenerator
from xpm_seq.traingenerator import TrainGenerator
from xpm_seq.cli.generate import _build_script


# --- PeriodicGenerator ---

def test_periodic_33k_35k_instruction_count():
    gen = PeriodicGenerator(period=[28, 26], start=[0, 0], resync=False)
    assert gen.ninstr == 53


def test_periodic_single_rate_instruction_count():
    gen = PeriodicGenerator(period=[91], start=[0], resync=False)
    assert gen.ninstr == 3


def test_periodic_generates_instrset_line():
    gen = PeriodicGenerator(period=[28], start=[0], resync=False)
    assert gen.instr[0] == "instrset = []"


def test_periodic_generates_branch_unconditional():
    """Infinite repeat should end with Branch.unconditional."""
    gen = PeriodicGenerator(period=[28], start=[0], repeat=-1, resync=False)
    assert "Branch.unconditional" in gen.instr[-1]


def test_periodic_merge_uses_single_code():
    """With merge=True, all requests should use ControlRequest([0])."""
    gen = PeriodicGenerator(period=[28, 26], start=[0, 0], merge=True, resync=False)
    for line in gen.instr:
        if "ControlRequest" in line:
            assert "ControlRequest([0])" in line


# --- TrainGenerator ---

def test_train_basic_instruction_lines():
    gen = TrainGenerator(
        train_spacing=910000, bunch_spacing=1,
        bunches_per_train=100, charge=None, repeat=-1,
    )
    assert gen.instr[0] == "instrset = []"
    assert any("Branch.unconditional" in line for line in gen.instr)


def test_train_finite_repeat():
    gen = TrainGenerator(
        train_spacing=91000, bunch_spacing=10,
        bunches_per_train=50, charge=None, repeat=10,
    )
    # Finite repeat should not have Branch.unconditional(first) but
    # should end with 1Hz sync loop
    last_lines = "\n".join(gen.instr[-3:])
    assert "1H" in last_lines


# --- _build_script output format ---

def test_build_script_has_psdaq_import():
    gen = PeriodicGenerator(period=[28], start=[0], resync=False)
    script = _build_script({0: "test"}, gen.instr)
    assert "from psdaq.seq.seq import *" in script


def test_build_script_has_seqcodes():
    gen = PeriodicGenerator(period=[28], start=[0], resync=False)
    script = _build_script({0: "test_code"}, gen.instr)
    assert "seqcodes" in script
    assert "test_code" in script


def test_build_script_has_instrset():
    gen = PeriodicGenerator(period=[28], start=[0], resync=False)
    script = _build_script({0: "test"}, gen.instr)
    assert "instrset = []" in script
    assert "instrset.append" in script


# --- CLI generate (via argv) ---

def test_generate_periodic_cli(tmp_path):
    """Test the CLI entry point produces a valid script file."""
    from xpm_seq.cli.generate import main

    outfile = str(tmp_path / "output.py")
    main([
        "periodic", "--periods", "28", "26",
        "--start", "0", "0",
        "--descriptions", "33kHz", "35kHz",
        "--no-resync",
        "-o", outfile,
    ])

    with open(outfile) as f:
        content = f.read()
    assert "from psdaq.seq.seq import *" in content
    assert "seqcodes" in content


def test_generate_train_cli(tmp_path):
    """Test the train CLI entry point."""
    from xpm_seq.cli.generate import main

    outfile = str(tmp_path / "train_output.py")
    main([
        "train",
        "--train-spacing", "910000",
        "--bunch-spacing", "1",
        "--bunches-per-train", "100",
        "--description", "burst",
        "-o", outfile,
    ])

    with open(outfile) as f:
        content = f.read()
    assert "from psdaq.seq.seq import *" in content
