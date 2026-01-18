k = int(input())
list_of_cow_time = list(list(map(int, input().split())) for _ in range(k))
list_of_cow_time.sort()
curr_time = 0 
for arr, time in list_of_cow_time:
    if arr > curr_time:
        curr_time = arr
        curr_time += time
    elif arr <= curr_time:
        curr_time += time
print(curr_time)
    