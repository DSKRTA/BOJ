from collections import deque

def bfs_knight_moves(l, start, end):
    directions = [(-2, -1), (-1, -2), (1, -2), (2, -1), (2, 1), (1, 2), (-1, 2), (-2, 1)]
    queue = deque([start])
    visited = [[False] * l for _ in range(l)]
    visited[start[0]][start[1]] = True
    steps = [[0] * l for _ in range(l)]
    
    while queue:
        x, y = queue.popleft()
        if (x, y) == end:
            return steps[x][y]
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < l and 0 <= ny < l and not visited[nx][ny]:
                visited[nx][ny] = True
                steps[nx][ny] = steps[x][y] + 1
                queue.append((nx, ny))
    return -1

t = int(input())
for _ in range(t):
    l = int(input())
    start = tuple(map(int, input().split()))
    end = tuple(map(int, input().split()))
    print(bfs_knight_moves(l, start, end))
