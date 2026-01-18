import math
M, N = map(int, input().split())
for number in range(M, N+1):
    if number ==2:
        print(number)
        continue

    if number%2 == 0 or number<2:
        continue
    
    geungeun = int(math.sqrt(number))+1
    divid = True

    for divide in range(3, geungeun, 2):
        if number%divide == 0:
            divid = False
    
    if divid:
        print(number)
'''def sieve_of_eratosthenes(M, N):
    if N < 2:
        return []  # 2보다 작은 범위에는 소수가 없음

    # 초기화: 0부터 N까지 모든 수를 소수(True)로 가정
    is_prime = [True] * (N + 1)
    is_prime[0] = is_prime[1] = False  # 0과 1은 소수가 아님

    # 2부터 시작하여 제곱근까지 확인
    for start in range(2, int(N**0.5) + 1):
        if is_prime[start]:
            # start의 배수들은 소수가 아님
            for multiple in range(start * start, N + 1, start):
                is_prime[multiple] = False

    # M 이상인 소수만 필터링
    primes = [num for num in range(M, N + 1) if is_prime[num]]

    return primes

# 사용자 입력
M, N = map(int, input("범위를 입력하세요 (M N): ").split())

# 소수 찾기
prime_numbers = sieve_of_eratosthenes(M, N)

# 소수 출력
for prime in prime_numbers:
    print(prime)
'''