import sys

N = int(sys.stdin.readline())
prices = [int(sys.stdin.readline()) for _ in range(N)]
prices.sort(reverse=True)

result = 0
for i in range(0, N, 3):
    if i + 2 < N:
        result += sum(prices[i:i+3]) - min(prices[i:i+3])
    else:
        result += sum(prices[i:])

print(result)