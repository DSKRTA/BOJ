import sys
input = sys.stdin.readline
n, m = map(int, input().split())
arr = list(map(int, input().split()))
dp = [[0] * int(n + 2) for _ in range(m + 1)]

def q(p, k):
    s = 0
    while p:
        s = (s + dp[k][p]) % 1000000007
        p -= (p & -p)
    return s

def u(p, k, v):
    while p <= n + 1:
        dp[k][p] = (dp[k][p] + v) % 1000000007
        p += (p & -p)

u(1, 0, 1)
for i in arr:
    for j in range(1, m + 1):
        u(i + 1, j, q(i, j - 1))

print(q(n + 1, m))

'''
크기가 N인 수열 A와 정수 K가 주어졌을 때, A의 증가하는 부분 수열 중에서 길이가 K인 것의 개수를 구해보자.
첫째 줄에 A의 증가하는 부분 수열 중에서 길이가 K인 것의 개수를 109+7로 나눈 나머지를 출력한다.
'''