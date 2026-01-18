t = int(input())
answer =[]
for _ in range(t):
    k = int(input())  
    n = int(input())  

    dp = [ [0] * (n + 1) for _ in range(k + 1) ]

    for i in range(1, n + 1):
        dp[0][i] = i

    for i in range(1, k + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i][j-1] + dp[i-1][j] # 이 아이디어가 가장 중요하다
    answer.append(dp[k][n])

for ans in answer:
    print(ans)

