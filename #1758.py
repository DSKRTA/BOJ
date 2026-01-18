n = int(input())
list_penalty = list(i+1 for i in range(-n, 0, 1))
list_tip = list(int(input()) for _ in range(n))
list_tip.sort()
list_total = []
for i in range(n):
    total = list_penalty[i] + list_tip[i]
    if total >= 0:
        list_total.append(total)
print(sum(list_total))
