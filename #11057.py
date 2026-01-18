n = int(input())
dp = [[0]*10 for _ in range(n+1)]

for j in range(10):
    dp[1][j] = 1

for i in range(2, n+1):
    for k in range(10):
        dp[i][k] = sum(dp[i-1][a] for a in range(k+1))

result = sum(dp[n]) % 10007

print(result)