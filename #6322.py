case_num = 1
while True:
    list_numbers = list(map(int, input().split()))
    if list_numbers == [0, 0, 0]:
        break    
    min_loc = list_numbers.index(-1)
    if min_loc == 0:
        loc = 'a'
    elif min_loc == 1:
        loc = 'b'
    else:
        loc = 'c'
    
    list_numbers.sort(reverse= True)
    list_numbers.pop()

    answer = ((list_numbers[0])**2 - (list_numbers[1])**2) ** (1/2)
    
    print('Triangle #' + str(case_num))
    case_num += 1

    print(loc, '=', format(answer, '.3f'))