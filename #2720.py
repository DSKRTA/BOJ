def cal_change(money):
    coin = []
    if money // 25 > 0:
        coin.append(money // 25)
    else:
        coin.append(0)
    money = money - (money//25)*25
    if money // 10 > 0:
        coin.append(money //10)
    else:
        coin.append(0)
    money = money - 10*(money//10)
    if money // 5 > 0:
        coin.append(money // 5)
    else:
        coin.append(0)
    coin.append(money - 5*(money//5))
    

    return coin

T = int(input())
result = []
for _ in range(T):
    result.append(cal_change(int(input())))

for res in result:
    print(res[0], res[1], res[2], res[3])