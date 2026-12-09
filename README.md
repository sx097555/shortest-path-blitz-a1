[![Shortest Path Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/sx097555/shortest-path-blitz-a1/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/sx097555/shortest-path-blitz-a1/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

An exact single-source shortest path solver in pure Python 3.13 (stdlib only) for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on [make.fun](https://make.fun/?ref=k2djtnsq&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## How it runs

The entry is `main.py` at the repository root. Each run reads one test case from `/input/<id>.in` (the only file in `/input`; standard input is closed) and writes one answer per query to `/output/<id>.out`. Input format: first line `N M Q`, then `M` lines `u v w` (directed edge `u -> v` of weight `w`), then `Q` lines `s t` (query). Each answer is the exact minimum total weight from `s` to `t`, or `-1` if `t` is unreachable.

```sh
python3 main.py
```

For local testing, `python3 main.py <infile> <outfile>` runs one case directly.

## The solver

Dijkstra with a binary heap (`heapq`), once per distinct query source, with three speed tricks:

| Trick | Why it helps |
|---|---|
| Queries grouped by source | Each source runs Dijkstra at most once; duplicate `(s, t)` pairs share one answer |
| Early stop per source | The search ends the moment the source's last asked target is settled — never past it |
| Generation-stamped distance array | One reusable `dist` array, validated by a per-source generation number, so a new source costs O(reach), never O(N) |
| `M == 0` fast path | No edges: only `s == t` answers `0`, the rest `-1`, with no search at all |

Edge cases handled exactly: unreachable targets (`-1`), self-loops, parallel edges (lightest wins naturally), zero-weight edges and zero-weight cycles, `s == t` (answer `0`, even with a self-loop), and repeated queries. All arithmetic is exact integer math — no floats — so answers above 2^53 (up to ~10^16 on the hidden tests) stay exact.

## Local verification

- Public examples: **4/4 pass** (ex1-brief, ex2-edges, ex3-single, p1-practice), byte-identical to the kit's reference outputs.
- File I/O mode (`/input/<id>.in` → `/output/<id>.out`) verified on the practice test: **0.14 s** wall time including Python start-up (cap 1.6 s).
- Brute-force cross-check: 11 hand-written edge cases + 300 random small graphs vs an independent per-query Dijkstra — **0 mismatches**.
- Hidden-test shapes timed locally (the grader runs ~4–8× slower than a fast laptop; caps are 0.6–1.65 s per test):

| Shape | Local time | Cap |
|---|---|---|
| Practice-like: 13,003 nodes, 27,207 edges, 10,000 queries, 3 sources | 0.11 s | 1.6 s |
| Many sources: 18,543 nodes, 28,255 edges, 1,050 queries, 291 sources | 0.06 s | 1.65 s |
| Oversize stress: 100,000 nodes, 500,000 edges, 10,000 queries, 3 sources | 2.86 s | — (beyond hidden bounds) |
