N, M = map(int, input().split())
board = [input() for _ in range(N)]
patterns = [['WBWBWBWB', 'BWBWBWBW'] * 4, ['BWBWBWBW', 'WBWBWBWB'] * 4]
min_paint = float('inf')

for i in range(N-7):
    for j in range(M-7):
        for pattern in patterns:
            paint_count = 0
            for x in range(8):
                for y in range(8):
                    if board[i + x][j + y] != pattern[x][y]:
                        paint_count += 1
            min_paint = min(min_paint, paint_count)

print(min_paint)