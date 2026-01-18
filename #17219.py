import sys
dictionary = {}
answer = []
N, M = map(int, sys.stdin.readline().split())
for i in range(N):
    a, b = sys.stdin.readline().split()
    dictionary[a] = b

for _ in range(M):
    site = sys.stdin.readline().strip()
    answer.append(dictionary[site])

for ans in answer:
    print(ans)
