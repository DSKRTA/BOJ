import sys
sys.setrecursionlimit(10000)

m, n, k = map(int, input().split())
grid = [[0]*n for _ in range(m)]

for _ in range(k):
    x1, y1, x2, y2 = map(int, input().split())
    for i in range(y1, y2):
        for j in range(x1, x2):
            grid[i][j] = 1

directions = [(1,0), (-1,0), (0,1), (0,-1)]

def dfs(x,y):
    grid[x][y] = 1
    area_size = 1

    for dx, dy in directions:
        nx = x+dx
        ny = dy+y
        if 0<=nx<m and 0<=ny<n and grid[nx][ny] == 0:
            area_size += dfs(nx, ny)
    return area_size

areas = []

for i in range(m):
    for j in range(n):
        if grid[i][j] == 0:
            areas.append(dfs(i, j))

areas.sort()
print(len(areas))
print(' '.join(map(str, areas)))
