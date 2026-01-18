N = int(input())
list_x = []
list_y = []
for _ in range(N):
    x, y = map(int, input().split())
    list_x.append(x)
    list_y.append(y)

list_x.append(list_x[0])
list_y.append(list_y[0])
#그러면 지금 xy는 각각 길이가 N+1인 상태
value1 = 0
value2 = 0

for i in range(N):
    value1 += list_x[i] * list_y[i+1]
    value2 += list_x[i+1] * list_y[i]

answer = abs(value1 - value2) / 2
print(answer)
