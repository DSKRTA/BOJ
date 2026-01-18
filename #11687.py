def whoiswinner(N, M):
    if N%2 == 0 and M%2 == 0:
        return 'B'
    else:
        return 'A'

N, M = map(int, input().split())
winner = whoiswinner(N, M)
print(winner)

#님 게임의 원리를 이해해보자