'''동전 N 종류 주어지고 그 동전들로 K값을 만들 떄 필요한 동전 개수의 최솟값을 구하시오'''
#함수를 정의한 형태를 잘 보자 그리디 알고리즘이란 주어진 상황에서 최적의 해를 찾는 것이다.
def min_coin_count(n, k, coins):
    count =0
    for coin in sorted(coins, reverse=True):
        if k == 0:
            break
        count += k // coin
        k %= coin
    return count

N, K = map(int, input().split())
coins = []
for i in range(N):
    coins.append(int(input()))

result = min_coin_count(N, K, coins)
print(result)
