
import pandas as pd

class TicTacToe:

    def __init__(self):
        self.df = pd.DataFrame([
            ["-", "-", "-"],
            ["-", "-", "-"],
            ["-", "-", "-"]
        ])

        self.user_input()

    def display_board(self):
        print(self.df.to_string(index=False, header=False))

    def user_input(self):

        print("Board Positions")
        print("""
1 2 3
4 5 6
7 8 9
""")

        self.display_board()

        for i in range(5):

            input1 = int(input("Player 1 (X): "))

            match input1:
                case 1:
                    row, col = 0, 0
                case 2:
                    row, col = 0, 1
                case 3:
                    row, col = 0, 2
                case 4:
                    row, col = 1, 0
                case 5:
                    row, col = 1, 1
                case 6:
                    row, col = 1, 2
                case 7:
                    row, col = 2, 0
                case 8:
                    row, col = 2, 1
                case 9:
                    row, col = 2, 2
                case _:
                    print("Invalid Input")
                    continue

            if self.df.loc[row, col] != "-":
                print("Position Already Occupied")
                continue

            self.df.loc[row, col] = "X"

            self.display_board()

            if self.check_winner("X"):
                print("Player 1 Wins")
                return

            if i == 4:
                break

            input2 = int(input("Player 2 (O): "))

            match input2:
                case 1:
                    row, col = 0, 0
                case 2:
                    row, col = 0, 1
                case 3:
                    row, col = 0, 2
                case 4:
                    row, col = 1, 0
                case 5:
                    row, col = 1, 1
                case 6:
                    row, col = 1, 2
                case 7:
                    row, col = 2, 0
                case 8:
                    row, col = 2, 1
                case 9:
                    row, col = 2, 2
                case _:
                    print("Invalid Input")
                    continue

            if self.df.loc[row, col] != "-":
                print("Position Already Occupied")
                continue

            self.df.loc[row, col] = "O"

            self.display_board()

            if self.check_winner("O"):
                print("Player 2 Wins")
                return

        print("Match Draw!")

    def check_winner(self, player):

        df = self.df

        # Rows
        if (
            (df.loc[0,0] == player and df.loc[0,1] == player and df.loc[0,2] == player) or
            (df.loc[1,0] == player and df.loc[1,1] == player and df.loc[1,2] == player) or
            (df.loc[2,0] == player and df.loc[2,1] == player and df.loc[2,2] == player) or

            # Columns
            (df.loc[0,0] == player and df.loc[1,0] == player and df.loc[2,0] == player) or
            (df.loc[0,1] == player and df.loc[1,1] == player and df.loc[2,1] == player) or
            (df.loc[0,2] == player and df.loc[1,2] == player and df.loc[2,2] == player) or

            # Diagonals
            (df.loc[0,0] == player and df.loc[1,1] == player and df.loc[2,2] == player) or
            (df.loc[0,2] == player and df.loc[1,1] == player and df.loc[2,0] == player)
        ):
            return True

        return False


obj = TicTacToe()
