# tiny-checkers-01-run-20261201

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ahmed1813544/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ahmed1813544/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 3,690 bytes of Python (standard library only) for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
strongest checkers engine in 4 KB of Python.

`main.py` is the whole engine. It talks to the trial env over HTTP, plays
English draughts (compulsory captures, multi-jumps, crowning ends the move)
with a negamax alpha-beta search: iterative deepening to a fixed node budget
(30,000 nodes a move, never a clock), a transposition table, killer moves
and a history table for ordering, quiescence through forced captures and
crowning steps, and a material + piece-square evaluation. Fully
deterministic: the same positions always give the same moves.

Local practice grades (kit's own env + scorer): trial-1 Elo 1071
(3 wins, 18 draws, 3 losses, all 24 games played, no timeouts);
trial-0 Elo 1087 (7 wins, 11 draws, 6 losses).

## License

MIT — see [LICENSE](LICENSE).
