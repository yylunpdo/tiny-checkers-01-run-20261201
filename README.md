# tiny-checkers-01-run-20261201 — The strongest checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yylunpdo/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yylunpdo/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in one file of standard-library Python (`main.py`,
3,468 bytes): alpha-beta search with iterative deepening under a fixed
node budget (never a clock), a transposition table with best-move
ordering, capture quiescence, and an evaluation of material (man 100,
king 160) plus piece-square terms. It plays the env's gauntlet through
`POST /game`, `/move`, `/resign`, following the OpenSpiel dialect of
English draughts: compulsory captures, multi-jumps, crowning ends the
move, no flying kings.

Deterministic: the same position always gets the same move, so a
replayed trial plays the same games.
