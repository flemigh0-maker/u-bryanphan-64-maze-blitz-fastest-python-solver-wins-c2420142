"""64-Maze Blitz: exact shortest path (4-directional) for a batch of grid mazes.

Algorithm: bidirectional breadth-first search, layer by layer, always
expanding the smaller frontier. Each maze is laid out once as a flat grid
padded with walls, so neighbours need no bounds checks. One marker
bytearray holds wall (1), unvisited open (0), visited-from-S (2) and
visited-from-E (3); two int arrays hold the distance from S / from E for
visited cells. When a forward step reaches a cell visited from E (or the
reverse), that gives a candidate answer; the search stops once
best <= dl_f + dl_b + 1, past which no undiscovered path can beat it
(any undiscovered path must cross an unexpanded layer on at least one
side, so it is at least dl_f + dl_b + 2 long). Unreachable mazes answer
-1. This is much faster than one-sided BFS on open grids and on mazes
where one end is boxed in a pocket (the small side is explored instead
of the whole grid); on one-cell-wide corridors it does about the same
work as one-sided BFS.

I/O contract (see the kit's RULES.txt): grading reads /input/<id>.in and
writes /output/<id>.out; stdin is closed and stdout is not read. The
free-sample check pipes stdin to stdout instead. So: if a .in file
exists under /input, use file mode; otherwise read stdin and print the
answers. Output is one integer per line, in input order.
"""
import sys, os

_MARK_TABLE = bytes(1 if b == 35 else 0 for b in range(256))  # '#' -> 1, else 0


def _solve_one(grid, w, s, e):
    n_cells = len(grid)
    mark = bytearray(grid.translate(_MARK_TABLE))
    df = [0] * n_cells
    db = [0] * n_cells
    mark[s] = 2
    mark[e] = 3
    fs = [s]
    fb = [e]
    dl_f = 0
    dl_b = 0
    best = None
    while fs and fb and (best is None or dl_f + dl_b + 1 < best):
        if len(fs) <= len(fb):
            dl_f += 1
            nxt = []
            ap = nxt.append
            for i in fs:
                n = i - w
                m = mark[n]
                if m == 0:
                    mark[n] = 2
                    df[n] = dl_f
                    ap(n)
                elif m == 3:
                    tot = dl_f + db[n]
                    if best is None or tot < best:
                        best = tot
                n = i + w
                m = mark[n]
                if m == 0:
                    mark[n] = 2
                    df[n] = dl_f
                    ap(n)
                elif m == 3:
                    tot = dl_f + db[n]
                    if best is None or tot < best:
                        best = tot
                n = i - 1
                m = mark[n]
                if m == 0:
                    mark[n] = 2
                    df[n] = dl_f
                    ap(n)
                elif m == 3:
                    tot = dl_f + db[n]
                    if best is None or tot < best:
                        best = tot
                n = i + 1
                m = mark[n]
                if m == 0:
                    mark[n] = 2
                    df[n] = dl_f
                    ap(n)
                elif m == 3:
                    tot = dl_f + db[n]
                    if best is None or tot < best:
                        best = tot
            fs = nxt
        else:
            dl_b += 1
            nxt = []
            ap = nxt.append
            for i in fb:
                n = i - w
                m = mark[n]
                if m == 0:
                    mark[n] = 3
                    db[n] = dl_b
                    ap(n)
                elif m == 2:
                    tot = dl_b + df[n]
                    if best is None or tot < best:
                        best = tot
                n = i + w
                m = mark[n]
                if m == 0:
                    mark[n] = 3
                    db[n] = dl_b
                    ap(n)
                elif m == 2:
                    tot = dl_b + df[n]
                    if best is None or tot < best:
                        best = tot
                n = i - 1
                m = mark[n]
                if m == 0:
                    mark[n] = 3
                    db[n] = dl_b
                    ap(n)
                elif m == 2:
                    tot = dl_b + df[n]
                    if best is None or tot < best:
                        best = tot
                n = i + 1
                m = mark[n]
                if m == 0:
                    mark[n] = 3
                    db[n] = dl_b
                    ap(n)
                elif m == 2:
                    tot = dl_b + df[n]
                    if best is None or tot < best:
                        best = tot
            fb = nxt
    return -1 if best is None else best


def solve_all(data):
    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        sp = lines[idx].find(b' ')
        r = int(lines[idx][:sp])
        c = int(lines[idx][sp + 1:])
        idx += 1
        w = c + 2
        # Flat grid padded with '#' (35) on every side: no bounds checks.
        grid = bytearray(b'#' * (w * (r + 2)))
        for j in range(r):
            row = lines[idx]
            idx += 1
            grid[(j + 1) * w + 1:(j + 1) * w + 1 + c] = row
        s = grid.find(83)  # 'S'
        e = grid.find(69)  # 'E'
        out.append(_solve_one(grid, w, s, e))
    return out


def main():
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    names = [n for n in names if n.endswith('.in')]
    if names:
        name = names[0]
        with open('/input/' + name, 'rb') as f:
            data = f.read()
        ans = solve_all(data)
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + name[:-3] + '.out', 'w') as f:
            f.write('\n'.join(map(str, ans)))
            f.write('\n')
    else:
        data = sys.stdin.buffer.read()
        ans = solve_all(data)
        sys.stdout.write('\n'.join(map(str, ans)))
        sys.stdout.write('\n')


if __name__ == '__main__':
    main()
