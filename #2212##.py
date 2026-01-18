N = int(input())
k =int(input())
list_sensor = list(map(int, input().split()))
list_sensor.sort()
array = []

for i in range(0, N-1):
    array.append(list_sensor[i+1] - list_sensor[i])

array.sort()
print(sum(array[:N-k]))

#https://yuna0125.tistory.com/48