def find_solution(N):
    factors = []
    while N%2 == 0:
        factors.append(2)
        N = N // 2 # N //= 2 도 가능

    for i in range(3, int(N**0.5) + 1, 2):
        while N % i == 0:
            factors.append(i)
            N //= i
    if N > 2:
        factors.append(N)
    return factors

N = int(input())
result = find_solution(N)
result.sort()
for res in result:
    print(res)





    
