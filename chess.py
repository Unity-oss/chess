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


for pos, piece in board.items():
    if piece.startswith("white_"):
        white_pos = pos
        white_piece = piece.split("_")[1]
        break

capturable = []

col = columns.index(white_pos[0])
row = rows.index(white_pos[1])

if white_piece == "pawn":
    for dc in [-1, 1]:  
        new_col_index = col + dc
        new_row_index = row + 1
        if 0 <= new_col_index < 8 and 0 <= new_row_index < 8:
            new_pos = columns[new_col_index] + rows[new_row_index]
            if new_pos in board and board[new_pos].startswith("black_"):
                capturable.append((board[new_pos], new_pos))

elif white_piece == "rook":
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for dc, dr in directions:
        c, r = col, row
        while True:
            c += dc
            r += dr
            if not (0 <= c < 8 and 0 <= r < 8):
                break
            pos_check = columns[c] + rows[r]
            if pos_check in board:
                if board[pos_check].startswith("black_"):
                    capturable.append((board[pos_check], pos_check))
                break  
if capturable:
    print("\nCapturable black pieces:")
    for piece, pos in capturable:
        print(f"{piece.split('_')[1]} at {pos}")
else:
    print("\nNo black pieces can be captured.")




# Assumptions and my Thought Processes

# 1. i will use only the pawn and the rook no other pieces
# 2. The board has columns a-h and rows 1-8
# 3. The user will place only 1 white piece
# 4. at least one black piece is required
# 5. duplicates are not allowed only 1 piece per square
# 6. pawns can only capture diagonally forward by one square
# 7. Rooks can capture in sttraight lines untill blocked by another piece
# 8. only the white piece is capturing black pieces
# 9. The program can stop if user types done and has input atleast 1 black piece