# Diagonal Fifteen

[![Competition](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![Rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/Villy1989/diagonal-fifteen-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![Reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/Villy1989/diagonal-fifteen-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)

This Python 3.13 solver reads four rows per puzzle from /input and writes one optimal move count per board to /output.

Each move charges one of three disjoint tile groups. The sum of their minimum costs bounds the remaining distance. Reflecting both cells and goals across the diagonal gives a second bound. Iterative deepening uses the larger one and skips immediate reversals. The blank changes checkerboard color on each move, so all solutions have the same parity.

Run python generate.py to rebuild patterns.txt. The generator explores free blank motion before charging a move to a tracked tile. The solver uses only the standard library.
