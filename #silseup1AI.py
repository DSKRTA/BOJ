N_PRIMES = 50
number = 2
count = 0

prime_list = []
while count < N_PRIMES:
    divisor = 2
    prime = True

    for i in range(divisor, number+1):
        if i != number and number % i == 0:
            prime = False
            break
    
    if prime:
        count += 1
        prime_list.append(number)
    number += 1

print(' '.join(map(str, prime_list)))