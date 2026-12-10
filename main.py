"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads the single batch file from /input/<id>.in and writes one answer line
per maze to /output/<id>.out (MAZE_INPUT_DIR / MAZE_OUTPUT_DIR override the
directories for local testing). Python 3.13, standard library only.

Method: bidirectional breadth-first search over a flat grid padded with a
wall border, so neighbour checks need no bounds tests. Both searches expand
level by level, always growing the smaller frontier first; the first cell
reached from both sides gives the shortest path length. Distances live in
plain int lists, the grid in one bytes object, and the input is tokenised
with a single C-level split.
"""

import os

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def shortest(grid, stride, s, e):
    """Shortest 4-directional path length from s to e, or -1 if unreachable."""
    # Fast path: E adjacent to S is a 1-step answer (both cells are open).
    if (grid[s - 1] == EXIT or grid[s + 1] == EXIT
            or grid[s - stride] == EXIT or grid[s + stride] == EXIT):
        return 1
    n = len(grid)
    ds = [-1] * n
    de = [-1] * n
    ds[s] = 0
    de[e] = 0
    front_s = [s]
    front_e = [e]
    wall = WALL
    offs = (-1, 1, -stride, stride)
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            nxt = []
            append = nxt.append
            for cell in front_s:
                d = ds[cell] + 1
                for off in offs:
                    nb = cell + off
                    if grid[nb] != wall and ds[nb] < 0:
                        if de[nb] >= 0:
                            return d + de[nb]
                        ds[nb] = d
                        append(nb)
            front_s = nxt
        else:
            nxt = []
            append = nxt.append
            for cell in front_e:
                d = de[cell] + 1
                for off in offs:
                    nb = cell + off
                    if grid[nb] != wall and de[nb] < 0:
                        if ds[nb] >= 0:
                            return d + ds[nb]
                        de[nb] = d
                        append(nb)
            front_e = nxt
    return -1


def main():
    in_dir = os.environ.get("MAZE_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAZE_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    toks = data.split()
    t = int(toks[0])
    i = 1
    answers = []
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        rows = toks[i:i + r]
        i += r
        stride = c + 2
        pad = b"#" * stride
        grid = pad + b"".join(b"#" + row + b"#" for row in rows) + pad
        s = grid.find(START)
        e = grid.find(EXIT)
        answers.append(str(shortest(grid, stride, s, e)))
    os.makedirs(out_dir, exist_ok=True)
    base = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, base + ".out"), "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    main()
