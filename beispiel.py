from mnk_game.Board import Board

board = Board(5, 5, 4)

board.display()

winner = board.winner()

while winner is None:
    for player_number in (1, 2):
        while True:
            move = input(f"Player number: {player_number} What's your move?(For example B3): ")
            try:
                row, col = board.check_move(move)
                board.place(row, col, player_number)
                break
            except ValueError as error:
                print(error)
                print("Please try again")
                
        board.display()
        winner = board.winner()

        if winner is not None or board.is_full():
            break

if winner is not None:
    print(f"The winner is player number {winner}!")
else:
    print("It's a draw!")

