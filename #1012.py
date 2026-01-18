import sys
sys.setrecursionlimit(10000)
def dfs(x,y):
        if visited[y][x]:
            return
        
        visited[y][x] = True
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        for dx,dy in directions:
            nx = dx + x
            ny = dy + y
            if 0<=nx<M and 0<=ny<N and baechu_map[ny][nx] == 1 and not visited[ny][nx]:
                dfs(nx, ny)

T = int(input())
answer = []
for _ in range(T):
    M, N, K = map(int, input().split())
    baechu_map = [[0] * M for _ in range(N)]

    for _ in range(K):
        locx, locy = map(int, input().split())
        baechu_map[locy][locx] = 1
    
    visited = [[False] * M for _ in range(N)]

    count = 0

    for i in range(N):
        for j in range(M):
            if baechu_map[i][j] == 1 and not visited[i][j]:
                dfs(j, i)
                count += 1
    answer.append(count)

for ans in answer:
    print(ans)