# Shortest Path Blitz — Fastest Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nyaa-desu/makefun-shortest-path-20261210/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nyaa-desu/makefun-shortest-path-20261210/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty **"Shortest Path Blitz: Fastest Solver Wins"**
([bounty page](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)).

## What it does

`main.py` (Python 3.13, standard library only) answers single-source
shortest-path queries on a large sparse directed graph with non-negative
integer edge weights. It reads one case from
`MAKEFUN_INPUT_DIR/<id>.in` and writes one exact integer answer per query
to `MAKEFUN_OUTPUT_DIR/<id>.out` (`-1` when the target is unreachable,
`0` when source equals target).

## How it is fast

- One Dijkstra run per distinct query source, never one per query.
- Each run stops as soon as every target of that source is settled.
- Distance arrays are allocated once and reused across sources via
  version stamps, so a run costs no O(N) setup even with hundreds of
  sources.
- Fast whole-file parsing (`map(int, data.split())`), binary heap
  (`heapq`), and exact integer arithmetic throughout — no floats, so
  answers above 2^53 stay exact.
- Repeated (source, target) pairs share one answer; the no-edge case
  skips the searches entirely.

## Files

- `main.py` — the solver
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
