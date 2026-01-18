N = int(input())
order = list(map(int, input().split()))
answer = True

for i in range(N):
    if i % 2 == 0:
        if order[i] % 2 ==0:
            print('NO')
            answer = False
            break
    elif i % 2 == 1:
        if order[i] % 2 == 1:
            print('NO')
            answer = False
            break
    
if answer == True:
    print('YES')