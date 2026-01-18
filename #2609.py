a, b =map(int, input().split())

set_a = set({i for i in range(1, a+1)})
set_b = set({i for i in range(1, b+1)})
set_ab = set_a.intersection(set_b)
set_ab = list(set_ab)
yaksu = []
for i in range(len(set_ab)):
    if a % set_ab[i] == 0 and b % set_ab[i] == 0:
        yaksu.append(set_ab[i])

min_baesu = (a*b) // max(yaksu)
print(max(yaksu))
print(min_baesu)
