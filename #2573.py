'''
def dfs(x, y):
    global ice
    if visited[x][y]:
        ice += 1
        return
    
    directions = [(1,0), (-1, 0), (0, 1), (0, -1)]
    visited[x][y] == True

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy
        if 0<=nx<m and 0<=ny<n and grid[nx][ny] != 0:
            dfs(nx, ny)


def melting(grid):
    directions = [(1,0), (-1, 0), (0, 1), (0, -1)]
    for i in range(m):
        for j in range(n):
            if grid[i][j] != 0:
                water_count = 0
                for dx, dy in directions:
                    ni = dx + i
                    nj = dy + j
                    if 0<=ni<m and 0<=nj<n and grid[ni][nj] == 0:
                        water_count += 1
                grid[i][j] = max(grid[i][j]- water_count, 0)
    return grid

n, m = map(int, input().split()) # n행 m열

grid = [[map(int, input().split())] for _ in range(n)]
visited = [[False] * (m) for _ in range(n)]
ice = 0
time_needed = 0

while (1 not in grid) or ice < 2:
    for i in range(m):
        for j in range(n):
            if grid[i][j] != 0 and not visited[i][j]:
                dfs(i, j)
    
    grid = melting(grid)
    time_needed += 1

if 1 not in grid:
    print(0)
else:
    print(time_needed)
'''
#First revision by Claude.ai == Time out
'''
def dfs(x, y):
    global ice, visited
    if visited[x][y]:
        return
    
    visited[x][y] = True
    ice += 1
    
    directions = [(1,0), (-1, 0), (0, 1), (0, -1)]
    
    for dx, dy in directions:
        nx = x + dx
        ny = y + dy
        if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] != 0:
            dfs(nx, ny)

def melting(grid):
    new_grid = [row[:] for row in grid]  # Create a copy of the grid
    directions = [(1,0), (-1, 0), (0, 1), (0, -1)]
    for i in range(n):
        for j in range(m):
            if grid[i][j] != 0:
                water_count = 0
                for dx, dy in directions:
                    ni = i + dx
                    nj = j + dy
                    if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] == 0:
                        water_count += 1
                new_grid[i][j] = max(grid[i][j] - water_count, 0)
    return new_grid

n, m = map(int, input().split())  # n rows, m columns

grid = [list(map(int, input().split())) for _ in range(n)]
time_needed = 0

while True:
    visited = [[False] * m for _ in range(n)]
    ice = 0
    ice_chunks = 0
    
    for i in range(n):
        for j in range(m):
            if grid[i][j] != 0 and not visited[i][j]:
                dfs(i, j)
                ice_chunks += 1

    if ice_chunks >= 2:
        print(time_needed)
        break
    
    if ice == 0:
        print(0)
        break
    
    grid = melting(grid)
    time_needed += 1
'''

import sys
sys.setrecursionlimit(10000)
# Second revision by claude.ai
def dfs(x, y):
    stack = [(x, y)]
    ice_size = 0
    melting_cells = []
    
    while stack: #recursion보다 스택을 활용
        cx, cy = stack.pop()
        if visited[cx][cy]:
            continue
        
        visited[cx][cy] = True
        ice_size += 1
        water_count = 0
        
        for dx, dy in directions:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < n and 0 <= ny < m:
                if grid[nx][ny] != 0:
                    if not visited[nx][ny]:
                        stack.append((nx, ny))
                else:
                    water_count += 1
        
        if water_count > 0:
            melting_cells.append((cx, cy, water_count))
    
    return ice_size, melting_cells

n, m = map(int, input().split())  # n rows, m columns
grid = [list(map(int, input().split())) for _ in range(n)]
directions = [(1,0), (-1,0), (0,1), (0,-1)]
time_needed = 0

while True:
    visited = [[False] * m for _ in range(n)]
    ice_chunks = 0
    total_ice = 0
    all_melting_cells = []
    
    for i in range(n):
        for j in range(m):
            if grid[i][j] != 0 and not visited[i][j]:
                ice_size, melting_cells = dfs(i, j)
                ice_chunks += 1
                total_ice += ice_size
                all_melting_cells.extend(melting_cells)
    
    if ice_chunks >= 2:
        print(time_needed)
        break
    
    if total_ice == 0:
        print(0)
        break
    
    for x, y, melt in all_melting_cells:
        grid[x][y] = max(grid[x][y] - melt, 0)
    
    time_needed += 1