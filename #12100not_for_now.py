import copy

# Move function that slides and combines tiles in the specified direction
def move(board, direction):
    def slide_and_combine(row):
        new_row = [i for i in row if i != 0]
        for i in range(len(new_row) - 1):
            if new_row[i] == new_row[i + 1]:
                new_row[i] *= 2
                new_row[i + 1] = 0
        return [i for i in new_row if i != 0] + [0] * (len(row) - len(new_row))
    
    if direction == 0:  # Up
        board = list(map(list, zip(*board)))
        for i in range(len(board)):
            board[i] = slide_and_combine(board[i])
        board = list(map(list, zip(*board)))
    elif direction == 1:  # Down
        board = list(map(list, zip(*board)))
        for i in range(len(board)):
            board[i] = slide_and_combine(board[i][::-1])[::-1]
        board = list(map(list, zip(*board)))
    elif direction == 2:  # Left
        for i in range(len(board)):
            board[i] = slide_and_combine(board[i])
    elif direction == 3:  # Right
        for i in range(len(board)):
            board[i] = slide_and_combine(board[i][::-1])[::-1]
    
    return board

# DFS function to explore all move sequences up to 5 moves
def dfs(board, move_count):
    global max_tile
    if move_count == 5:
        max_tile = max(max_tile, max(map(max, board)))
        return
    
    for direction in range(4):
        new_board = move(copy.deepcopy(board), direction)
        if new_board != board:
            dfs(new_board, move_count + 1)

# Read input
n = int(input())
board = [list(map(int, input().split())) for _ in range(n)]
max_tile = 0

dfs(board, 0)
print(max_tile)
