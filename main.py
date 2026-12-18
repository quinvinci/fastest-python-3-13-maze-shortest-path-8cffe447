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
    # Build padded grid: w+2 per row, top/bottom pad rows
    pw = w + 2
    ph = h + 2
    # Padded: top row of walls, then each row with wall at left/right, bottom row of walls
    pad = bytearray(35 for _ in range(pw * ph))  # all walls
    start_idx = -1
    end_idx = -1
    for y in range(h):
        row = lines[y]
        row_offset = (y + 1) * pw + 1
        for x in range(w):
            c = row[x]
            if c == 83:  # 'S'
                start_idx = row_offset + x
                pad[row_offset + x] = 46  # '.'
            elif c == 69:  # 'E'
                end_idx = row_offset + x
                pad[row_offset + x] = 46  # '.'
            elif c == 35:  # '#'
                pad[row_offset + x] = 35
            else:  # '.'
                pad[row_offset + x] = 46
    if start_idx == -1 or end_idx == -1:
        return "-1"
    result = solve_maze_bytes(bytes(pad), pw, ph, start_idx, end_idx)
    return str(result)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The grader passes <id> as argv[1] via the case id
    # If argv has a case id, use it; else read from stdin/files
    if len(sys.argv) > 1:
        case_id = sys.argv[1]
    else:
        # No case id given - fall back to reading all .in files
        files = sorted(f for f in os.listdir(input_dir) if f.endswith('.in'))
        for case_id in files:
            case = case_id[:-3]  # strip .in
            in_path = os.path.join(input_dir, case_id)
            out_path = os.path.join(output_dir, case + ".out")
            results = []
            with open(in_path, "rb") as f:
                data = f.read()
            # Split by double newlines (empty line separator between mazes)
            # Treat each non-empty block as one maze
            blocks = data.split(b"\n\n")
            for blk in blocks:
                blk = blk.strip()
                if not blk:
                    continue
                lines = blk.split(b"\n")
                is_valid = all(len(line) == len(lines[0]) for line in lines) if lines else False
                if not is_valid:
                    continue
                results.append(solve_one_maze(lines))
            os.makedirs(output_dir, exist_ok=True)
            with open(out_path, "w") as f:
                f.write("\n".join(results))
        return

    case = case_id[:-3] if case_id.endswith('.in') else case_id
    in_path = os.path.join(input_dir, case + ".in")
    out_path = os.path.join(output_dir, case + ".out")

    results = []
    with open(in_path, "rb") as f:
        data = f.read()
    # Split by blank lines (double newline)
    blocks = data.split(b"\n\n")
    for blk in blocks:
        blk = blk.strip()
        if not blk:
            continue
        lines = blk.split(b"\n")
        results.append(solve_one_maze(lines))

    os.makedirs(output_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(results))


if __name__ == "__main__":
    main()