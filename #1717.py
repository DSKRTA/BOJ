def find(parent, x):
    if parent[x] != x:
        parent[x] =find(parent, parent[x])
    return parent[x]
'''주어진 요소가 속한 집합의 대표를 찾습니다. 경로 압축을 사용하여 효율성 향상'''
def union(parent, rank, x, y):
    rootX = find(parent, x)
    rootY = find(parent, y)

    if rootX != rootY:
        if rank[rootX] > rank[rootY]:
            parent[rootY] = rootX
        elif rank[rootX] < rank [rootY]:
            parent[rootX] = rootY
        else:
            parent[rootY] = rootX
            rank[rootX] += 1
#두 집합을 합치는 함수. 각 집합의 루트를 찾아서 랭크에 따라 합친다. 랭크를 합칠 때 트리의 높이를 최소화하여 효율성을 높이기 위해 사용

n, m = map(int, input().split())
parent = {i: i for i in range(n+1)}
rank = {i: 0 for i in range(n+1)}
answer = []

for case in range(m):
    k,a,b = map(int, input().split())
    if k == 0:
        union(parent, rank, a, b)
    else:
        if find(parent, a) == find(parent, b):
            answer.append('YES')
        else:
            answer.append('NO')
for ans in answer:
    print(ans)