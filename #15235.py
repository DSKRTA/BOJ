N = int(input())
queue_for_pizza = list(map(int, input().split()))
list_of_time = [0] * N
time = 0
while 0 in list_of_time:
    for i in range(N):
        if queue_for_pizza[i] > 0:
            queue_for_pizza[i] -= 1
            time += 1
            if queue_for_pizza[i] == 0:
                list_of_time[i] = time        

print(' '.join(map(str, list_of_time)))