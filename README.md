# Chess Capture Checker

A small Python CLI program that lets you place one white piece and up to 16 black pieces on a chessboard, then prints which black pieces the white piece can capture.

## Features

- Accepts a white piece and position.
- Accepts 1–16 black pieces, with `done` to finish.
- Rejects invalid pieces, out-of-bound coordinates, and duplicate squares.
- Calculates capturable black pieces for the selected white piece.

## Supported Pieces

- White: pawn, rook
- Black: pawn, rook

## Requirements

- Python 3.8+

## How to Run

1. Open a terminal in this project folder.
2. Run the program:

```bash
python chess.py
```

## Input Format

All piece inputs must be in the form:

```
piece coordinate
```

Examples:

```
pawn a5
rook d6
```

To stop adding black pieces (after adding at least one), type:

```
done
```

## Example Session

```
Enter your white piece and position (e.g., pawn a5): rook d4
Placed white rook at d4.
Enter a black piece and position or 'done' to finish: pawn d6
Placed black pawn at d6.
Enter a black piece and position or 'done' to finish: rook b4
Placed black rook at b4.
Enter a black piece and position or 'done' to finish: done

Capturable black pieces:
pawn at d6
rook at b4
```

## Notes

- The program assumes standard chess coordinates (a–h, 1–8).
- See the end of [chess.py](chess.py) for documented assumptions.
