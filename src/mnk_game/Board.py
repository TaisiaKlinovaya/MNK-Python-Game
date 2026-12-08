import numpy as np

class Board:
    def __init__(self, m, n, k):
        self.m = m
        self.n = n
        self.k = k
        self.array = np.zeros((m,n), dtype=int)

    def place(self, row, col, player_number):
        if not (0 <= row < self.m and 0 <= col < self.n):
            raise ValueError("Ungültige Position")

        if player_number not in (1, 2):
             raise ValueError("Ungültige Spielernummer")
        
        if self.array[row, col] != 0:
            raise ValueError("Platz ist schon besetzt")
        
        self.array[row, col] = player_number

    def check_move(self, move):

        dict_col = {}

        for i in range(self.n):
            dict_col[chr(97 + i)] = i

        move = move.strip().lower()

        if len(move) < 2:
            raise ValueError("Invalid move")
        
        col_letter = move[0]

        try:
            row = int(move[1:]) - 1
        except ValueError:
            raise ValueError("Invalid row number")

        if not 0 <= row < self.m:
            raise ValueError("Invalid row")

        if col_letter not in dict_col:
            raise ValueError("Invalid column")

        col = dict_col[col_letter]

        return row, col

    def display(self):
        print("  " + " ".join(chr(97 + col) for col in range(self.n)))

        symbols = {
            0: ".",
            1: "X",
            2: "O"
        }

        for row in range(self.m):
            print(row + 1, end=" ")

            for col in range(self.n):
                value = self.array[row, col]
                print(symbols[value], end=" ")

            print()

    def winner(self):
        for row in range(self.m):
            for col in range(self.n):
                value = self.array[row, col]

                if value == 0:
                    continue

                if col + self.k <=self.n:
                    count = 0

                    for i in range(self.k):
                        if self.array[row, col + i] == value:
                            count += 1

                    if count == self.k:
                        return value

                if row + self.k <= self.m:
                    count = 0

                    for i in range(self.k):
                        if self.array[row + i, col] == value:
                            count += 1

                    if count == self.k:
                        return value

                if row + self.k <= self.m and col + self.k <= self.n:
                    count = 0 
                    for i in range(self.k):
                        if self.array[row + i, col + i] == value:
                            count += 1

                    if count == self.k:
                        return value

                if row + self.k <= self.m and col - self.k + 1 >= 0:
                    count = 0 
                    for i in range(self.k):
                        if self.array[row + i, col - i] == value:
                            count += 1
                
                    if count == self.k:
                        return value
                
        return None

    def is_full(self):
        return not np.any(self.array == 0)

                    
