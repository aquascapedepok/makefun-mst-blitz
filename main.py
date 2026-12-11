"""Exact MST solver for make.fun 'Minimum Spanning Tree Blitz'.

Reads the single file in /input, writes the answer to /output/<id>.out.
Algorithm: Kruskal with edges packed into single integers
(w << 32 | u << 16 | v; vertices < 65536), so sorting is one C-level
sort of ints, plus union-find with path halving and union by size.
"""
import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return "0"
    # nums[1] is m; the edge triples follow.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    del nums
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(us, vs, ws)]
    del us, vs, ws
    edges.sort()

    parent = [-1] * n  # root holds -size, others hold parent index
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] >= 0:
            p = parent[ru]
            if parent[p] >= 0:
                parent[ru] = parent[p]
            ru = p
        rv = v
        while parent[rv] >= 0:
            p = parent[rv]
            if parent[p] >= 0:
                parent[rv] = parent[p]
            rv = p
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += e >> 32
            taken += 1
            if taken == need:
                return str(total)
    return "-1"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(solve(data) + "\n")


if __name__ == "__main__":
    main()
