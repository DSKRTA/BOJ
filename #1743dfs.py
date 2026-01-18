import sys
sys.setrecursionlimit(10000)

def dfs(x, y):
    global count

    visited[x][y] = True
    count += 1
    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    for dx, dy in directions:
        nx, ny = x+dx, y+dy
        if 0 <= nx < n and 0 <= ny < m and not visited[nx][ny] and grid[nx][ny]==1:
            dfs(nx, ny)


n, m, k = map(int, input().split())

grid = [[0] *m for _ in range(n)] #주어진 2차원 배열을 0으로 초기화
visited = [[False] * m for _ in range(n)] # 방문 여부를 확인하는 boolean 가치 초기화

for _ in range(k): #음식물이 있는 곳을 1로 표시
    r, c = map(int, input().split())
    grid[r-1][c-1] = 1

max_size = 0

for i in range(n):
    for j in range(m):
        if grid[i][j] == 1 and not visited[i][j]: #음식물을 찾는 과정 찾은 후에 dfs를 돌려서 얼마나 여러개가 인접해있는지 확인. 만약 이미 방문한 적이 있는 음식물이라면 굳이 탐색하지 않아도 최대가 아님을 알 수 있으니 visited가 false일 떄만 탐색하게 설계됨
            count = 0
            dfs(i, j)
            max_size = max(max_size, count)

print(max_size)
