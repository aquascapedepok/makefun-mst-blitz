"""Minimum Spanning Tree Blitz solver (make.fun, Python 3.13 stdlib).

Contract: read the only file in the input directory, write the MST
total weight (or -1 when disconnected) to the matching .out file.

Method: Kruskal over edges packed into single integers. Vertex ids
stay below 65536 under the contest limits, so an edge packs as
weight << 32 | u << 16 | v and one built-in sort orders by weight.
Union-find keeps the set size negated at each root.
"""
import os


def find(parent, x):
    # Path halving: point every visited node at its grandparent.
    while parent[x] >= 0:
        nxt = parent[x]
        if parent[nxt] >= 0:
            parent[x] = parent[nxt]
        x = nxt
    return x


def solve(data):
    fields = list(map(int, data.split()))
    n = fields[0]
    if n == 1:
        return "0"
    starts = fields[2::3]
    ends = fields[3::3]
    weights = fields[4::3]
    del fields
    packed = [
        (w << 32) + (u << 16) + v
        for u, v, w in zip(starts, ends, weights)
    ]
    del starts, ends, weights
    packed.sort()

    parent = [-1] * n
    total = 0
    chosen = 0
    target = n - 1
    root_of = find
    for edge in packed:
        head = (edge >> 16) & 65535
        tail = edge & 65535
        if head == tail:
            continue  # a loop never joins a spanning tree
        root_u = root_of(parent, head)
        root_v = root_of(parent, tail)
        if root_u == root_v:
            continue
        if parent[root_u] > parent[root_v]:
            root_u, root_v = root_v, root_u
        parent[root_u] += parent[root_v]
        parent[root_v] = root_u
        total += edge >> 32
        chosen += 1
        if chosen == target:
            return str(total)
    return "-1"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        payload = handle.read()
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as handle:
        handle.write(solve(payload) + "\n")


if __name__ == "__main__":
    main()
