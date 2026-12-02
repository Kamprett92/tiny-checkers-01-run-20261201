# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Kamprett92/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Kamprett92/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python, built for the
make.fun tiny-checkers-01-run-20261201 bounty. It plays 8x8 English
draughts (OpenSpiel dialect) against the house ladder through the env
at `MAKEFUN_ENV_URL`.

## The engine

`main.py` is the whole engine: bitboard move generation (compulsory
captures with full multi-jump continuation, crowning ends the move),
iterative-deepening alpha-beta to a fixed node budget, a transposition
table, history move ordering, and capture-extension quiescence. The
evaluation is material (man 100, king 175) plus piece-square terms and
a trade term that rewards the side ahead as pieces come off. The
search is deterministic: a fixed node count per move, never a clock,
no unseeded randomness, so a replay plays the same moves.

Local practice trials against the kit env rate it at a mean Elo of
1,223 over the first three practice instances (1,249 / 1,190 / 1,230),
above the depth-6 house level and around the depth-8 level.

## Run it

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

Python 3.13 standard library only; `main.py` reads no other file.

## License

MIT, see `LICENSE`.
