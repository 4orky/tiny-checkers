# tiny-checkers

A checkers engine in 4 KB of Python for the make.fun bounty
"tiny-checkers-01-run-20261201" (English draughts, OpenSpiel dialect:
compulsory captures, crowning ends the move, 40-ply no-capture draw,
400-ply cap).

`main.py` is the whole entry: an lzma-packed payload (FORMAT_ALONE,
latin-1 literal) that unpacks to the engine plus a small env driver.
It talks to the contest env at `MAKEFUN_ENV_URL` and plays the trial.

## Engine (v4)

- 32-square bitboard with bit-parallel move generation: diagonal
  steps for all pieces at once via masked shifts; multi-jumps are
  extended recursively with the moving piece lifted, exactly as the
  referee generates them, so a jump sequence may land back on its
  origin square.
- Quiet promotions carry the crown bit into the search tree (a man
  that steps to the last rank is a king inside the tree, not a dead
  man) — worth a great deal in promotion races.
- Evaluation: material (man 100, king 130) plus piece-square terms
  and a trade-down term, computed through 16-bit half-board lookup
  tables; the values are unchanged from the previous version.
- Search: iterative-deepening alpha-beta with PVS and LMR, a
  transposition table on single-int keys/entries, killer and history
  move ordering, and a capture extension at the horizon (a leaf is
  never a position with a capture available). One cumulative node
  budget per move (8,000 nodes) sizes every search from the position
  alone — no clock reads, fully deterministic.
- Correctness: move generation and evaluation were fuzz-verified
  against the reference implementation on 34,593 positions with zero
  divergence, and the packed move paths were checked legal on 4,027
  moves; in a full local trial the engine's legal-move sets agreed
  with the env referee on every one of 405 moves.

## Local results (practice trial-0, grade-local)

- Batch of 8 trials at the shipped configuration: Elo 1274, 1306,
  1239, 1239, 1190, 1230, 1162, 1282 — mean 1240, median 1239,
  range 1162–1306, aggregate 35W 114D 43L over 192 games, every
  trial fully played inside the 360-second clock.
- The same batch protocol on the previous versions gave means of
  1025 (the version currently entered, best single trial 1072) and
  about 1000 for the PVS/LMR build (best single trial 1093): this
  version's worst trial beats either predecessor's best.
- Head-to-head from the 24 trial ballots, both colours, 48 games at
  the shipped budget: +442 Elo against the PVS/LMR build and
  +504 Elo against the version currently entered.

## Licence

MIT (see LICENSE). The claim file `.makefun/owner.json` names the
entrant wallet.
