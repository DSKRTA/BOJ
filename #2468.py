import sys
sys.setrecursionlimit(10000)

def dfs(x, y, visited, rain, map_area):
    visited[x][y] = True

    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    for dx, dy in directions:
        nx = dx+x
        ny = dy+y
        if 0<=nx<n and 0<=ny<n and not visited[nx][ny] and map_area[nx][ny] > rain:
            dfs(nx, ny, visited, rain, map_area)

n = int(input())
map_area = [list(map(int, input().split())) for _ in range(n)]
max_rain = max(map(max, map_area))
answer = 0

for r in range(0, max_rain+1):
    visited = [[False]* n for _ in range(n)]
    safe_area = 0

    for i in range(n):
        for j in range(n):
            if map_area[i][j] > r and not visited[i][j]:
                dfs(i, j, visited, r, map_area)
                safe_area += 1
    
    answer = max(answer, safe_area)

print(answer)
