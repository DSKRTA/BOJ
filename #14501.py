N = int(input())
t = []
p = []
dp = [0] * (N + 1)

for _ in range(N):
    ti, pi = map(int, input().split())
    t.append(ti)
    p.append(pi)

for i in range(N-1, -1, -1):
    if i + t[i] <= N:
        dp[i] = max(p[i] + dp[i + t[i]], dp[i+1])
    else:
        dp[i] = dp[i + 1]

print(dp[0])

#동적 걔획법 좀 익히자 존나 이해 안되노 메커니즘은 알겠는데 내가 구현할 자신이 없음
