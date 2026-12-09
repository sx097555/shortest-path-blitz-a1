#!/usr/bin/env python3
"""Shortest Path Blitz — fastest solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out
(file I/O per the competition rules; stdin/stdout are not used in grading).
Local use: `python3 main.py <infile> <outfile>` runs one case directly.

Method: Dijkstra (heapq) once per distinct query source, stopping as soon
as every target asked from that source is settled. Exact integer weights
(no floats), so answers above 2**53 stay exact.

Speed notes:
- One fast parse: bytes.split() + map(int, ...).
- Distances live in one reusable array stamped by a per-source generation
  number, so a new source costs O(reach), never O(N).
- M == 0 fast path: only s == t answers 0, the rest -1.
- A source's search stops the moment its last asked target is settled.
"""

import os
import sys
from heapq import heappush, heappop

INF = 1 << 62  # any path is < 25000 * 10**12 < 2.5e16, so this is safe


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    pos = 3
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))

    ans = [-1] * q
    if m == 0:
        # No edges: only s == t is reachable (distance 0).
        for i in range(q):
            if nums[pos] == nums[pos + 1]:
                ans[i] = 0
            pos += 2
        return "\n".join(map(str, ans)) + "\n"

    # Group queries by source: each source runs Dijkstra at most once.
    by_src = {}
    for i in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        by_src.setdefault(s, []).append((i, t))

    dist = [0] * n        # valid only where seen[] == gen
    seen = [0] * n
    gen = 0
    push = heappush
    pop = heappop
    for s, qs in by_src.items():
        # targets still unsettled for this source; duplicates share one entry
        pending = {}
        for i, t in qs:
            pending.setdefault(t, []).append(i)
        if s in pending:
            for i in pending.pop(s):
                ans[i] = 0
        if not pending:
            continue

        gen += 1
        dist[s] = 0
        seen[s] = gen
        heap = [(0, s)]
        left = len(pending)
        adj_local = adj
        dist_local = dist
        seen_local = seen
        while heap and left:
            d, u = pop(heap)
            if seen_local[u] != gen or d != dist_local[u]:
                continue
            targets = pending.pop(u, None)
            if targets is not None:
                for i in targets:
                    ans[i] = d
                left -= 1
                if not left:
                    break
            for v, w in adj_local[u]:
                nd = d + w
                if seen_local[v] != gen or nd < dist_local[v]:
                    dist_local[v] = nd
                    seen_local[v] = gen
                    push(heap, (nd, v))
    return "\n".join(map(str, ans)) + "\n"


def main() -> None:
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        names.sort()
        case_id = names[0][:-3]
        in_path = os.path.join("/input", names[0])
        out_path = os.path.join("/output", case_id + ".out")
        os.makedirs("/output", exist_ok=True)
    with open(in_path, "rb") as f:
        data = f.read()
    out = solve(data)
    with open(out_path, "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
