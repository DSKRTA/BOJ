n = int(input())
list_of_win = list(map(int, input().split()))
m = int(input())
list_of_loss = list(map(int, input().split()))
K = int(input())

dp = [[-float('inf')] * (m+1) for _ in range(n+1)]
dp[0][0] = 0
for i in range(n+1):
    for j in range(m+1):
        if i < n:
            dp[i+1][j] = max(dp[i+1][j], dp[i][j]+ list_of_win[i])
        if j < m:
            current_score = max(dp[i][j]*K//100, dp[i][j] - list_of_loss[j])
            dp[i][j+1] = max(dp[i][j+1], current_score)
    
result = max(max(row) for row in dp)
print(result)
