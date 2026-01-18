from collections import deque

def bfs(graph, start):
    visited = [False] * (len(graph) + 1)
    order = []
    queue = deque([start])
    visited[start] = True
    
    while queue:
        node = queue.popleft()
        order.append(node)
        
        for neighbor in sorted(graph[node]):
            if not visited[neighbor]:
                queue.append(neighbor)
                visited[neighbor] = True
                
    return order

# 예제 그래프
n, m, r = map(int, input().split())
graph = {i: [] for i in range(1, n + 1)}
for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

# BFS 탐색 순서 출력
order = bfs(graph, r)
for i, node in enumerate(order, start=1):
    print(f"{i}: {node}")
