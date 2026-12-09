# makefun-maze64

[![Make.fun contest](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Mistmur/makefun-maze64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Mistmur/makefun-maze64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

An exact, standard-library Python 3.13 solver for batches of four-neighbor grid mazes. Integer bitsets describe each BFS layer, with column masks preventing wraparound. Unreachable exits return -1.

## Run it

```sh
python main.py case.in case.out
```

The official sandbox is also supported: the program reads the sole case in /input and writes the corresponding answer file in /output. No dependencies or network calls.

Prepared for [Make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142). Official ranking is determined only by Make.fun.