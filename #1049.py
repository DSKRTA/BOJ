N, M = map(int, input().split())
list_six_one = list(map(int, input().split()) for _ in range(M))
list_six = []
list_one = []

for six, one in list_six_one:
    list_six.append(six)
    list_one.append(one)
list_six.sort()
list_one.sort()
six = list_six[0]
one = list_one[0]
#이런 식으로 리스트에 넣었다가 정렬보다는 바로바로 입력 한 줄 씩 받아서 
#작으면 최소다 식으로 저장하는게 낫다

if six > one *6:
    smallest_cost = one * N

elif six < one*(N%6):
    smallest_cost = (N//6 +1) * six

else:
    smallest_cost = (N // 6) * six + (N%6) * one

print(smallest_cost)
