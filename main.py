import os
import sys
from collections import deque

def solve_maze_bytes(grid: bytes, w: int, h: int, start: int, end: int) -> int:
    """Bidirectional BFS on a wall-padded flat byte grid.
    grid is a bytes object w*h cells, pad=#. start/end are indices into it.
    Returns shortest path length or -1.
    """
    if start == end:
        return 0

    qs = deque([start])
    qe = deque([end])
    ds = [-1] * (w * h)
    de = [-1] * (w * h)
    ds[start] = 0
    de[end] = 0

    while qs and qe:
        if len(qs) <= len(qe):
            for _ in range(len(qs)):
                cur = qs.popleft()
                cd = ds[cur] + 1
                for n in (cur - w, cur + w, cur - 1, cur + 1):
                    if grid[n] != 35:  # ord('#') = 35
                        if ds[n] == -1:
                            ds[n] = cd
                            if de[n] != -1:
                                return cd + de[n]
                            qs.append(n)
        else:
            for _ in range(len(qe)):
                cur = qe.popleft()
                cd = de[cur] + 1
                for n in (cur - w, cur + w, cur - 1, cur + 1):
                    if grid[n] != 35:
                        if de[n] == -1:
                            de[n] = cd
                            if ds[n] != -1:
                                return cd + ds[n]
                            qe.append(n)
    return -1


def solve_one_maze(lines: list[bytes]) -> str:
    h = len(lines)
    w = len(lines[0])
    pw = w + 2
    ph = h + 2
    pad = bytearray(b'#' * (pw * ph))
    start_idx = -1
    end_idx = -1
    for y in range(h):
        row = lines[y]
        ro = (y + 1) * pw + 1
        for x in range(w):
            c = row[x]
            if c == 83:  # 'S'
                start_idx = ro + x
            elif c == 69:  # 'E'
                end_idx = ro + x
            elif c == 35:  # '#'
                pad[ro + x] = 35
            else:  # '.'
                pad[ro + x] = 46
    if start_idx == -1 or end_idx == -1:
        return "-1"
    # Mark start and end as open
    pad[start_idx] = 46
    pad[end_idx] = 46
    result = solve_maze_bytes(bytes(pad), pw, ph, start_idx, end_idx)
    return str(result)


def solve_all_mazes(in_path: str, out_path: str) -> None:
    """Read all mazes from in_path, solve each, write answers to out_path."""
    with open(in_path, "rb") as f:
        data = f.read()
    blocks = data.split(b"\n\n")
    out_lines = []
    for blk in blocks:
        blk = blk.strip()
        if not blk:
            continue
        lines = blk.split(b"\n")
        out_lines.append(solve_one_maze(lines))
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(out_lines))


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) > 1:
        case_id = sys.argv[1]
        if case_id.endswith(".in"):
            case_id = case_id[:-3]
        in_path = os.path.join(input_dir, case_id + ".in")
        out_path = os.path.join(output_dir, case_id + ".out")
        solve_all_mazes(in_path, out_path)
    else:
        for fn in sorted(os.listdir(input_dir)):
            if not fn.endswith(".in"):
                continue
            case = fn[:-3]
            solve_all_mazes(
                os.path.join(input_dir, fn),
                os.path.join(output_dir, case + ".out"),
            )


if __name__ == "__main__":
    main()