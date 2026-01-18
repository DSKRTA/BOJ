from collections import deque

def bfs(n, start, goal):
    visited = [[False]*n for _ in range(n)]
    steps = [[0]*n for _ in range(n)]
    x, y = start[0], start[1]
    directions = [(-2, -1), (-2, 1), (0, -2), (0, 2), (2, -1), (2, 1)]
    visited[start[0]][start[1]] = True
    queue = deque([start])
    
    while queue:
        x, y = queue.popleft()
        if (x, y) == goal:
            return steps[x][y]
        for dx, dy in directions:
            nx, ny = x+ dx, y+dy
            if 0<= nx < n and 0<= ny < n and not visited[nx][ny]:
                visited[nx][ny] = True
                steps[nx][ny] = steps[x][y] + 1
                queue.append((nx, ny))
    return -1

n = int(input())
a, b, c, d = map(int, input().split())
start = (a, b)
goal = (c, d)
print(bfs(n, start, goal))