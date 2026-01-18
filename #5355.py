import math
T = int(input())
list_of_orders = list(list(input().split()) for _ in range(T))
result= []
for k in range(T):
    length = len(list_of_orders[k])
    ans = float(list_of_orders[k][0])
    for i in range(1, length):
        if str(list_of_orders[k][i]) == '@':
            ans *= 3
        elif str(list_of_orders[k][i]) == '%':
            ans += 5
        elif str(list_of_orders[k][i]) == '#':
            ans -= 7
    result.append(ans)

for res in result:
    print(format(res, ".2f"))