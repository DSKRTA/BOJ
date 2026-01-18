def find_answer(a, b):
    operations = 0
    
    while b > a:
        if b % 10 == 1:
            b //= 10
        elif b % 2 == 0:
            b //= 2
        else:
            return -1
        
        operations += 1
    
    return operations + 1 if b == a else -1

a, b =map(int, input().split())
print(find_answer(a,b))
