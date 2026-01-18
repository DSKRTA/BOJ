def dfs(x,y):
    if x == n-1 and y == 0:
        return True
    
    visited[y][x] = True

    directions = [(1, 0), (0, -1)]

    for dx, dy in directions:
        nx = dx + x
        ny = dy + y
        if 0 <= nx < n and 0 <= ny < m and grid[ny][nx] == 1 and not visited[ny][nx]:
            if dfs(nx, ny):
                return True
            
    return False

n, m = map(int, input().split())
grid = [[map(int, input().split())] for _ in range(m)]
visited = [[False]* n for _ in range(m)]

if dfs(0,4):
    print('Yes')
else:
    print('No')

from collections import deque
n, m = map(int, input().split())
graph = [list(map(int, input().split())) for _ in range(m)]

q = deque([(0, 0)])

while q:
    r, c = q.popleft()

    for i in [(0, 1), (1, 0)]:
        nr = r + i[0]
        nc = c + i[1]

        if 0<=nr<m and 0<=nc<n and graph[nr][nc] == 1:	# 갈수있는 지역
            graph[nr][nc] += graph[r][c]
            q.append((nr, nc))

if graph[m-1][n-1]+1 == n+m:
    print('Yes')
else:
    print('No')
