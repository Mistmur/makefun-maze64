"""64-Maze Blitz: exact 4-neighbour shortest path for every maze in a batch.

Input:  T, then T mazes, each "R C" followed by R lines of C characters
        ('.' open, '#' wall, 'S' start, 'E' exit).
Output: T lines, the fewest steps from 'S' to 'E' (or -1 if unreachable).

Search: one bitboard per maze (one bit per cell, held in a single int, so a
whole BFS layer costs a handful of C-level integer operations instead of a
Python loop per cell).  Bit i means (row = i // C, col = i % C) of the maze
turned 180 degrees, which keeps every 4-neighbour relation and every distance
but lets the whole grid be joined into one int with a single int(text, 2) call.
"""

import os
import sys

# The mask is the PASSABLE set: open cells ('.', 'S', 'E') are 1, walls 0.
_TRANS = bytes.maketrans(b".#SE", b"1011")

# (full, no_first_col, no_last_col) per (rows, cols), so a repeated maze size
# pays the mask arithmetic once.
_LAYOUT = {}


def _layout(h, w):
    """Masks for an h by w flat bit layout: all cells, all but first/last col."""
    key = (h, w)
    lay = _LAYOUT.get(key)
    if lay is None:
        full = (1 << (h * w)) - 1
        rep = full // ((1 << w) - 1)  # bit 0 of every row
        lay = (full, full ^ rep, full ^ (rep << (w - 1)))
        _LAYOUT[key] = lay
    return lay


def _distance(rows, h, w):
    """Fewest steps between 'S' and 'E' in one maze, or -1."""
    blob = b"".join(rows)
    n = h * w
    nb = int(blob.translate(_TRANS), 2)  # open cells
    # blob index p sits at bit n - 1 - p (180-degree turn of the grid).
    start = n - 1 - blob.index(83)  # 'S'
    goal = n - 1 - blob.index(69)  # 'E'
    _full, no_first, no_last = _layout(h, w)

    frontier = 1 << start
    nb ^= frontier  # a cell is expanded once: drop it as it is used
    goal_bit = 1 << goal
    dist = 0
    while frontier:
        dist += 1
        f = frontier
        nxt = (
            ((f & no_last) << 1)  # east
            | ((f & no_first) >> 1)  # west
            | (f << w)  # south
            | (f >> w)  # north
        ) & nb
        if nxt & goal_bit:
            return dist
        nb ^= nxt
        frontier = nxt
    return -1


def solve(data):
    """Answer lines for a whole input batch, as bytes."""
    tok = data.split()
    if not tok:
        return b""
    pos = 1
    out = []
    for _ in range(int(tok[0])):
        h = int(tok[pos])
        w = int(tok[pos + 1])
        pos += 2
        out.append(_distance(tok[pos:pos + h], h, w))
        pos += h
    return ("\n".join(map(str, out)) + "\n").encode()


def _judge_paths():
    """('/input/<id>.in', '/output/<id>.out') when the grader mounted a case."""
    try:
        names = os.listdir("/input")
    except OSError:
        return None
    for name in names:
        if name.endswith(".in"):
            stem = name[:-3]
            try:
                os.makedirs("/output", exist_ok=True)
            except OSError:
                pass
            return "/input/" + name, "/output/" + stem + ".out"
    return None


def main(argv=None):
    argv = sys.argv if argv is None else argv
    paths = _judge_paths()
    if paths is None and len(argv) > 2:
        paths = (argv[1], argv[2])
    if paths is not None:
        with open(paths[0], "rb") as fh:
            data = fh.read()
        out = solve(data)
        with open(paths[1], "wb") as fh:
            fh.write(out)
        return 0
    # Local fallback: stdin -> stdout.
    out = solve(sys.stdin.buffer.read())
    sys.stdout.buffer.write(out)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
