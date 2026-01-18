from collections import deque

def bfs_maze(n, m, maze):
    # 이동할 네 방향 정의 (상, 하, 좌, 우)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    visited = [[False] * m for _ in range(n)]
    queue = deque([(0, 0)])
    visited[0][0] = True
    steps = [[0] * m for _ in range(n)]
    steps[0][0] = 1  # 시작점도 하나의 칸으로 세기 때문에 1로 초기화
    
    while queue:
        x, y = queue.popleft()
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if 0 <= nx < n and 0 <= ny < m and not visited[nx][ny] and maze[nx][ny] == 1:
                visited[nx][ny] = True
                queue.append((nx, ny))
                steps[nx][ny] = steps[x][y] + 1
    
    return steps[n - 1][m - 1]

# 입력 받기
n, m = map(int, input().split())
maze = []
for _ in range(n):
    maze.append(list(map(int, input().strip())))

# 최단 경로 출력
print(bfs_maze(n, m, maze))
