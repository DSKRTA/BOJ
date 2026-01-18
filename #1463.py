def make_one(n):
    dp = [0] * (n+1)
    # dp[1]은 0이기에 for 루프는 2부터 n+1까지이다
    # dp[i]란 i라는 수를 1로 만들기 위한 최소 연산 횟수
    for i in range(2, n+1):
        dp[i] = dp[i - 1] + 1
        if i % 2 == 0:
            dp[i] = min(dp[i], dp[i // 2] +1)
        if i % 3 == 0:
            dp[i] = min(dp[i], dp[i //3] + 1)
    return dp[n]

n = int(input())
print(make_one(n))
