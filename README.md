# u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bg4sgp/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bg4sgp/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python 3.13 exact shortest-path solver for batches of 64 grid mazes. It reads a batch from `/input/<id>.in` and writes one answer line per maze to `/output/<id>.out`: the fewest 4-directional steps from `S` to `E`, or `-1` if unreachable.

## How it works

Bidirectional breadth-first search over a flat grid padded with a wall border, so neighbour checks need no bounds tests. Both searches expand level by level, always growing the smaller frontier first; the first cell reached from both sides gives the shortest path length. Distances live in plain int lists, the grid in one bytes object, and the input is tokenised with a single C-level split — no per-cell coordinate pairs, dicts or sets. An adjacency fast path returns 1 immediately when `E` sits next to `S`.

## Run it

```sh
python3 main.py
```

(Local testing: set `MAZE_INPUT_DIR` / `MAZE_OUTPUT_DIR` to override the `/input` and `/output` directories.)

## Results

- Public examples: all 3 pass (ex1-brief, ex2-edges, p1-practice).
- Practice test (40 mazes, ~212,000 cells): ~0.05 s wall on this machine, far inside the 0.75 s cap.
- Correctness: verified against a naive BFS on 5,200 random mazes (open grids, dense walls, serpentine corridors, boxed-in pockets, 2x2 to 120x120) with zero mismatches.

---

<sub>Built with Muse for make.fun — https://make.fun/r/gxfzhvwe</sub>
