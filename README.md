# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/4orky/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/4orky/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for
[The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: a bitboard alpha-beta search with a
transposition table, killer moves and a history table, capture extension,
iterative deepening to a fixed node budget (8,000 nodes a move), and the
house's own evaluation (material + piece-square terms + a trade term).
It plays the trial through the env at `MAKEFUN_ENV_URL`, one game after
another, and exits when the trial is over. No clock, no randomness: the
same position always gets the same move, so a replay plays the same game.

`main.py` is the entry `makefun compress` packed from the readable
engine `source.py` (LZMA stub). Only `main.py` is committed — the
4,096-byte per-file cap leaves no room for the readable source beside
it, so `source.py` travels with the submission's build transcript
instead. `main.py` reads no other file of this repository.

## Local result

Practice trial-0 (kit's `grade-local`, run live against the env):
1 win, 19 draws, 4 losses — **Elo 1072**, against the house ladder
(random 0 … nodes-125k+2 2022). The house baseline (checkers-lite,
depth 7) scores 470 on the same instance.
