board = {}
valid_pieces = ["pawn", "rook"]
columns = "abcdefgh"
rows = "12345678"

while True:
    user_input = input("Enter your white piece and position (e.g., pawn a5): ").lower().strip()
    try:
        piece, pos = user_input.split()
        if piece not in valid_pieces:
            print("Invalid piece! Choose 'pawn' or 'rook'.")
            continue
        if len(pos) != 2 or pos[0] not in columns or pos[1] not in rows:
            print("Invalid position! Use format a1–h8.")
            continue
        board[pos] = f"white_{piece}"
        print(f"Placed white {piece} at {pos}.")
        break
    except ValueError:
        print("Please use the format: piece position (e.g., pawn a5)")

black_count = 0 

while True:
    user_input = input("Enter a black piece and position or 'done' to finish: ").lower().strip()

    if user_input == "done":
        if black_count == 0:
            print("You must add at least one black piece before finishing.")
            continue
        else:
            break

    try:
        piece, pos = user_input.split()

        if piece not in valid_pieces:
            print("Invalid piece! Choose 'pawn' or 'rook'.")
            continue

        if len(pos) != 2 or pos[0] not in columns or pos[1] not in rows:
            print("Invalid position! Use format a1–h8.")
            continue

        if pos in board:
            print("That square is already occupied! Try again.")
            continue

        board[pos] = f"black_{piece}"
        print(f"Placed black {piece} at {pos}.")
        black_count += 1

    except ValueError:
        print("Please use the format: piece position (e.g., pawn d6)")