# New module: headless simulation engine for XPM timing sequences.
#
# Extracted from the Engine class and SeqUser.execute() simulation loop
# in psdaq/psdaq/seq/seqplot.py (commit c8bbd1a), stripped of all
# PyQt5 / plotting dependencies.

from .seq import preproc


class Engine:
    """Simulation state for one sequence engine.

    Mirrors the Engine class from seqplot.py (lines 21-38).
    Each Instruction subclass calls methods on this object
    via its execute(engine) method.
    """

    def __init__(self):
        self.request = 0        # current event-code request bitmask
        self.instr = 0          # instruction pointer (index into instrset)
        self.frame = 0          # current frame/bucket counter
        self.ccnt = [0] * 4     # 4 conditional counters
        self.done = False       # True when branch-to-self detected
        self.returnaddr = None  # saved return address for Call/Return
        self.modes = 0          # bitmask: 1 = FixedRate used, 2 = ACRate used


class HeadlessSimulator:
    """Run a sequence program without PyQt5 or hardware.

    Iterates the instruction set, advancing the Engine until
    engine.frame exceeds the stop frame or engine.done is set.
    Collects (frame, request) pairs whenever request != 0.
    """

    @staticmethod
    def simulate(instrset, start_frame=0, stop_frame=910000):
        """Simulate *instrset* and return per-bit event counts.

        Parameters
        ----------
        instrset : list[Instruction]
            Already preprocessed instruction list (macros expanded).
        start_frame : int
            First frame (inclusive) to record events.
        stop_frame : int
            Simulation stops when engine.frame >= stop_frame.

        Returns
        -------
        dict  {bit_index: list_of_frames}
            For each event-code bit that fired, the list of frame
            numbers at which it was asserted.
        """
        engine = Engine()
        engine.frame = start_frame

        events = {}          # bit -> [frame, ...]
        max_iterations = stop_frame * 10  # safety cap
        iterations = 0

        while not engine.done and engine.frame < stop_frame:
            if engine.instr >= len(instrset):
                break

            old_frame = engine.frame
            instrset[engine.instr].execute(engine)

            # Record any request made at the current frame
            if engine.request != 0:
                frame = old_frame
                req = engine.request
                for bit in range(16):
                    if req & (1 << bit):
                        events.setdefault(bit, []).append(frame)

            iterations += 1
            if iterations > max_iterations:
                break

        return events


def load_script(path):
    """Load a sequence script and return (instrset, seqcodes, metadata).

    Reads *path*, replaces ``from psdaq.seq.seq import *`` with
    ``from xpm_seq.seq import *`` so the script can run locally,
    then exec()s the result to obtain ``instrset`` and ``seqcodes``.

    Parameters
    ----------
    path : str
        Path to a .py sequence script.

    Returns
    -------
    tuple (instrset, seqcodes)
        instrset : list[Instruction]  — raw instruction list (before preproc)
        seqcodes : dict               — {bit: description} mapping
    """
    source = open(path).read()

    # Replace psdaq import so the script uses our vendored module
    source = source.replace(
        'from psdaq.seq.seq import *',
        'from xpm_seq.seq import *',
    )

    config = {
        'title': 'TITLE',
        'descset': None,
        'instrset': None,
        'seqcodes': None,
        'repeat': False,
    }
    exec(compile(source, path, 'exec'), {}, config)

    instrset = config['instrset']
    seqcodes = config.get('seqcodes') or {}

    return instrset, seqcodes
