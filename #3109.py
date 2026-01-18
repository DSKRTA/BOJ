import sys
sys.setrecursionlimit(1000000)

r, c = map(int, input().split())
grid = [list(input()) for _ in range(r)]

directions = [(-1, 1), (0, 1), (1, 1)]

def dfs(x, y):
    if y == c -1:
        return True
    
    for dx, dy in directions:
        nx, ny = dx+x, dy+y
        if 0<=nx <r and grid[nx][ny] == '.':
            grid[nx][ny] = 'x'
            if dfs(nx, ny):
                return True
    return False

count = 0
for i in range(r):
    if dfs(i, 0):
        count += 1

print(count)

'''이 코드에서 dfs를 활용하는데 오른쪽 끝에서 출발한다는 조건 때문에 평소처럼 i j를 다 사용하는 것이 아닌
i하나만 있어도 탐색을 시작할 수 있다.'''