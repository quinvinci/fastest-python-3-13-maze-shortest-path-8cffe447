# Fastest Python 3.13 Maze Shortest-Path Solver

Bidirectional level-BFS shortest-path solver for grid mazes. Built for the
[make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/quinvinci/fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/quinvinci/fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

## Approach

Uses **bidirectional level BFS** on a wall-padded flat `bytes` grid:

- Each maze is padded with a one-cell wall border so neighbour checks never wrap or go out of bounds
- Two frontiers expand level-by-level (S-side and E-side), alternating on the smaller frontier
- Visited distances stored in flat `list[int]` arrays for O(1) lookup
- Path length = distance(S→meet) + distance(E→meet)
- Pure Python 3.13 stdlib: only `os`, `sys`, `collections.deque`

## Usage

```bash
python3 main.py <case-id>
```

Reads from `$MAKEFUN_INPUT_DIR/<case-id>.in` (or `/input/<case-id>.in`),
writes to `$MAKEFUN_OUTPUT_DIR/<case-id>.out` (or `/output/<case-id>.out`).

## License

MIT