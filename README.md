# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Farras45/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Farras45/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,086 bytes of Python: node-budget alpha-beta with a transposition table, iterative deepening, capture extension, killer/history move ordering and a piece-square evaluation for English draughts (OpenSpiel dialect). Fully deterministic — every move comes from the position, the game's moves and the trial seed only.

## Run it

```sh
python3 -P -s main.py
```

The engine talks to the make.fun env at `MAKEFUN_ENV_URL` and plays up to 24 games a trial against the house ladder.

<sub>Entered on [make.fun](https://make.fun/?ref=5pr0457j&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
