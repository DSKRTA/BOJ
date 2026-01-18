N = int(input())
list_mnt = list(map(int, input().split()))

max_hunt = 0
count = 0

for i in range(1, N):
    if list_mnt[i] > list_mnt[count]:
        max_hunt = max(max_hunt, i - count - 1)
        count = i

max_hunt = max(max_hunt, N - count - 1)

print(max_hunt)
