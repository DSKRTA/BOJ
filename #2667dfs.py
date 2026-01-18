N = int(input())
apartment = [list(map(int, input())) for _ in range(N)]

directions = [(-1,0), (1,0), (0,-1), (0,1)]

visited = [[False]*N for _ in range(N)]
'''
def dfs(x, y):
    count = 1
    visited[x][y] = True

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy
        if 0<=nx<N and 0<=ny<N and not visited[nx][ny] and apartment[nx][ny] == 1:
            count += dfs(nx, ny)
    return count
'''
def dfs(x, y):
    count = 1
    stack = [(x, y)]
    visited[x][y] = True

    while stack:
        x, y = stack.pop()

        for dx, dy in directions:
            nx = x + dx
            ny = y + dy

            if 0<=nx<N and 0<=ny<N:
                if not visited[nx][ny] and apartment[nx][ny] == 1:
                    visited[nx][ny] = True
                    stack.append((nx, ny))
                    count += 1
    return count

result = []

for i in range(N):
    for j in range(N):
        if apartment[i][j] == 1 and not visited[i][j]:
            result.append(dfs(i, j))

result.sort()
print(len(result))
for count in result:
    print(count)

