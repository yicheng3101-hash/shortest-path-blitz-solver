# Shortest Path Blitz Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yicheng3101-hash/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yicheng3101-hash/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## What it does

`main.py` answers single-source shortest path queries on a large sparse
directed graph with non-negative integer edge weights. It reads one case
from the file in `MAKEFUN_INPUT_DIR` (default `/input`) and writes one
answer line per query to `MAKEFUN_OUTPUT_DIR` (default `/output`).
Standard input and output are not used.

Input: `N M Q`, then `M` lines `u v w` (directed edge `u -> v`, weight `w`),
then `Q` lines `s t` (query). Output: for each query, the exact minimum
total weight from `s` to `t`, or `-1` if unreachable. Answers are exact
integers (no floats — totals can exceed 2^53).

## Method

- Queries are grouped by source; one Dijkstra (binary heap, `heapq`) runs
  per distinct source, and each run stops as soon as every target that
  source was asked about has been settled.
- Repeated `(s, t)` pairs share one answer.
- Distances live in two flat arrays reused across sources with a
  per-source stamp, so there is no O(N) allocation per source.
- Input is parsed in one bulk read (`bytes.split()` + `map(int, ...)`).

## Performance (local, Python 3.12)

- Public practice test (13,003 nodes / 27,207 edges / 10,000 queries):
  ~0.13 s.
- Max-size stress (25,000 nodes / 60,000 edges / 50,000 queries): ~0.37 s.
- Verified against an independent per-query Dijkstra reference on 60
  randomized small cases (zero weights, parallel edges, self-loops,
  unreachable targets) plus medium and chain cases with weights above
  2^53 — all exact.

## License

MIT — see [LICENSE](LICENSE).
