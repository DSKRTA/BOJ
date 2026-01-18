a, b, c = map(int, input().split())

if a == b == c:
    prize = 10000 + 1000* a
elif a==b:
    prize = 1000 + 100* a
elif c==b:
    prize = 1000 + 100* b
elif a==c:
    prize = 1000 + 100* a
else:
    k = max(a, b, c)
    prize = 100 * k

print(prize)