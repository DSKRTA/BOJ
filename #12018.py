n, m =map(int, input().split())
required_m = []

for _ in range(n):
    p, l = map(int, input().split())
    list_of_m = list(map(int, input().split()))
    if p + 1 <= l:
        required_m.append(1)
    else:
        list_of_m.sort(reverse=True)
        required_m.append(list_of_m[l-1])

total = []
required_m.sort()

for num in required_m:
    if sum(total) >= m:
        total.pop()
        break
    else:
        total.append(num)

print(len(total))