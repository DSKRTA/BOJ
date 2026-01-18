K = int(input())
list_of_time = list(map(int, input().split()))
list_of_time.sort()
total_time = 0
for i in range(K):
    time = list_of_time[i] * K
    K -= 1
    total_time = total_time + time
print(total_time)