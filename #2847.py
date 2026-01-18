N = int(input())
list_of_scores = list(int(input()) for _ in range(N))
count = 0
for i in range(N-1, 0, -1):
    while list_of_scores[i-1] >= list_of_scores[i]:
        count += 1
        list_of_scores[i-1] -= 1

print(count)
