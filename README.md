[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/zhulan1011-stack/Shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/zhulan1011-stack/Shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Per-Source Sprinter — Shortest Path Blitz

A Python 3.13 solver for make.fun's Shortest Path Blitz: for each test case it
answers up to 50,000 directed shortest-path queries (weights 0 to 10^12,
answers are exact integers) and is ranked by CPU time among the entries that
pass every hidden test.

Why this design: the naive approach runs one Dijkstra per query — up to
50,000 runs. This solver runs **one Dijkstra per distinct query source** and
stops the moment every target of that source has been settled, so total work
tracks the test's reach bound (≤160,000) instead of the query count. Repeated
queries and `s == t` queries are answered from the same pass.

Implementation notes:

- Whole-file parse with a single `map(int, ...)` over the raw bytes; the
  input is consumed positionally, never re-scanned.
- Adjacency as plain lists of `(to, weight)` tuples — one build pass.
- Distance and target bookkeeping use flat arrays with a per-source stamp
  counter, so no dictionary is touched inside the Dijkstra loop and no
  per-source arrays are allocated.
- Sources with no outgoing edges answer `-1` for all their targets without
  touching the heap.
- Standard library only; reads the single case in `/input` and writes
  `/output/<id>.out`, one exact integer per line (`-1` when unreachable).

Local measurements (1 CPU, Python 3.12; the graders run 3.13): all four
public examples reproduced exactly, and reach-bounded synthetic cases at the
hidden tests' maximum sizes finish in 0.10–0.38 s against per-test caps of
0.6–1.65 s.
