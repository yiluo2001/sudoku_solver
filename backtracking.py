def printBoard(board):
    for i in range(9):
        for j in range(9):
            print(str(board[i][j]) + " ", end="")
        print()

def findEmpty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

def valid(board, position, number):
    for i in range(9):
        if board[i][position[1]] == number:
            return False
    for j in range(9):
        if board[position[0]][j] == number:
            return False
    for i in range((position[0] // 3) * 3, (position[0] // 3) * 3 + 3):
        for j in range((position[1] // 3) * 3, (position[1] // 3) * 3 + 3):
            if board[i][j] == number:
                return False
    return True

def solve(board):
    empty = findEmpty(board)
    if not empty:
        return True
    for i in range(1, 10):
        if valid(board, empty, i):
            board[empty[0]][empty[1]] = i
            if solve(board):
                return True
            board[empty[0]][empty[1]] = 0
    return False

board = [
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0]
]

printBoard(board)
solve(board)
print()
printBoard(board)

"""board = [
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0]
]"""