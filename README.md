# P002 — Tic-Tac-Toe Game with AI

A small deterministic Python minimax method, extracted from the accepted original foundation project. This is an educational algorithm and JSON command-line demo, not a new research app or custom graphical interface.

## Run locally
Requires Python 3.10+; standard library only. No installation, account or network needed. From this folder:

```sh
python -B tictactoe.py --board XX.OO....
python -B tictactoe.py --board .........
python -B -m unittest discover -v
```

The first command recommends index 2. Cells are row-major indices 0–8; use nine `X`, `O` or `.` characters. X starts. Play stops at a win. Output contains board, turn, result and best_move (null for a terminal board). Invalid or unreachable boards exit nonzero. The original empty-board default is unchanged. The API exposes `validate`, `winner`, `move`, and `best_move`; `move` returns a new board.

Minimax scores +1 for X, −1 for O and 0 for a draw; ties choose the first index. No depth bonus or learned model is used. The original exhaustive test walks **every opponent continuation from the empty board for AI X and AI O**, retaining its zero-loss assertions. This does not claim every tied AI policy has been enumerated. Additional characterization checks all possible nine-cell strings and independently generated reachable states. Tests and demo are local software checks only.

## Provenance and rights
`SOURCE-PROVENANCE.json` records exact source hashes and the original test-class extraction. The production Python file is copied byte-for-byte. The foundation README describes these as original educational builds; that is an attribution fact, **not proof of ownership or redistribution clearance**. No license is assigned; final licensing and publication are undecided. Intake search links are not implementation source repositories. No shared browser UI, other project's implementation, historical outputs, private data, media or weights are included. No browser parity is newly claimed.

See [license scope and provenance](docs/NOTICE.md).
