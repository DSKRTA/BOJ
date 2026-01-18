N = int(input())
list_of_rope = list(int(input()) for _ in range(N))
list_of_rope.sort(reverse=True)
max_weight = -float('inf')

for i in range(0, N):
    weight = int(list_of_rope[N-1-i]) * len(list_of_rope)
    max_weight = max(max_weight, weight)
    list_of_rope.pop()

print(max_weight)


