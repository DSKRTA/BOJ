N = int(input())
list_num =list(map(int, input().split()))

if N == 1:
    print('A')
elif N == 2:
    if list_num[0] == list_num[1]:
        print(list_num[0])
    else:
        print("A")   
else:
    if list_num[0] == list_num[1]:
        a = 0
        b = list_num[1]
    else:
        a = (list_num[2] - list_num[1]) // (list_num[1] - list_num[0])
        b = list_num[1] - a* list_num[0]

    consistent = True
    for i in range(1, N):
        if list_num[i] != list_num[i-1] * a + b:
            consistent = False
            break
        
    if consistent:
        print(list_num[-1]*a +b)
    else:
        print('B')