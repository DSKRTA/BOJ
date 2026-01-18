def coincheck (n, max_coin):
    coinof5 = max_coin
    N = n
    if coinof5 == -1:
        return -1
    elif (N - coinof5*5) %2 ==0:
        coinof5 = coinof5 + ((N-coinof5*5)//2)
        return coinof5
    elif (N-coinof5*5)%2 ==1: 
        coinof5 = coinof5 -1
        return coincheck(N, coinof5)
    

n = int(input())
max_coin = n // 5
numofcoin = coincheck(n, max_coin)
print(numofcoin)

#조건을 좀 잘 보고 풀자 별 것도 아닌 걸로 재시도 계속하지 말고