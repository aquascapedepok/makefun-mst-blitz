[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/aquascapedepok/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/aquascapedepok/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# makefun-mst-blitz

Minimum Spanning Tree Blitz: Fastest Solver Wins.

Entrypoint: `main.py` (Python 3.13, standard library only). No build step;
make.fun runs it once per test, reading `/input/<id>.in` and writing
`/output/<id>.out`.

Algorithm: exact Kruskal with edges packed into single integers
(`w << 32 | u << 16 | v`; at most 50,000 vertices), one C-level sort, and
union-find with path halving and union by size. Disconnected graphs print
`-1`; a single vertex prints `0`.

Test evidence: kit grade-local 7/7, score 100; 1,000 random graphs checked
against an independent Prim reference plus edge cases (n=1, loops, parallel
edges, disconnected, weight 2^62-1, totals past 2^63). Benchmark on
n=50,000, m=100,000 shapes: ~170 ms median locally, well under the
1.05-1.28 s per-test caps.

Entered on make.fun as @aquascapedepok.
