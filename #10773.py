k =int(input())
list_num = []

for _ in range(k):
    inputnum = int(input())
    if inputnum == 0:
        list_num.pop()
    else:
        list_num.append(inputnum)

print(sum(list_num))