# Shortest Path Blitz: single-source shortest path queries on a large sparse
# directed graph with non-negative integer edge weights.
#
# Reads the one case file from MAKEFUN_INPUT_DIR (default /input) and writes
# the answers to MAKEFUN_OUTPUT_DIR (default /output). Standard input and
# standard output are not used.
#
# Method: group the queries by source, run one Dijkstra (binary heap, exact
# integers) per distinct source, and stop each run as soon as every target
# that source was asked about has been settled. Distances are kept in two
# flat arrays reused across sources with a per-source stamp, so no O(N)
# allocation happens per source.

import os
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    in_path = None
    stem = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            stem = name[:-3]
            break

    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source; within a source, by target. Repeated pairs
    # share one answer, so each distinct (s, t) is settled only once.
    by_src = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        targets = by_src.get(s)
        if targets is None:
            by_src[s] = {t: [i]}
        else:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [i]
            else:
                lst.append(i)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    stamp = 0

    for s, targets in by_src.items():
        stamp += 1
        remaining = len(targets)
        dist[s] = 0
        seen[s] = stamp
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if dist[u] != d:
                continue
            lst = targets.get(u)
            if lst is not None:
                for i in lst:
                    ans[i] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != stamp or nd < dist[v]:
                    seen[v] = stamp
                    dist[v] = nd
                    heappush(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write("\n".join(map(str, ans)))
        fh.write("\n")


if __name__ == "__main__":
    main()
