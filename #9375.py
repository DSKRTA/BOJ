def make_fashion():
    n = int(input())
    if n == 0:
        return 0
    else: 
        cloth = {}
        for _ in range(n):
            name, type = input().split()
            cloth[type] = cloth.get(type, 0) + 1
        
        total = 1
        for numbers in cloth.values():
            total *= (numbers + 1)
        
        return total - 1

T = int(input())
answer = []
for _ in range(T):
    answer.append(make_fashion())

for ans in answer:
    print(ans)

        
