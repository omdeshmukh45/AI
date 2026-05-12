def solve_n_queens(n):
    board = [["." for _ in range(n)] for _ in range(n)]

    col = [False] * n
    d1 = [False] * (2 * n)
    d2 = [False] * (2 * n)

    def solve(row):
        if row == n:
            for r in board:
                print("".join(r))
            print()
            return True

        for c in range(n):
            if not col[c] and not d1[row + c] and not d2[row - c + n]:

                board[row][c] = "Q"
                col[c] = d1[row + c] = d2[row - c + n] = True

                if solve(row + 1):
                    return True

                board[row][c] = "."
                col[c] = d1[row + c] = d2[row - c + n] = False

        return False

    solve(0)


# call
solve_n_queens(8)