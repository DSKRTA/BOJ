from collections import deque

def bfs_min_cost(graph, start, end):
    queue = deque([start])
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    while queue:
        current_node = queue.popleft()
        for neighbor in graph[current_node]:
            if distances[neighbor] == float('inf'):
                distances[neighbor] = distances[current_node] + 1
                queue.append(neighbor)
    return distances[end]

a, b = map(int, input().split())
n, m = map(int, input().split())
graph = {i: [] for i in range(1, n+1)}

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

result = bfs_min_cost(graph, a, b)

if result == float('inf'):
    print(-1)
else:
    print(result)
