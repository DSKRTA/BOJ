def get_nulbi():
    k = int(input())
    coords = []
    for j in range(k):
        a, b = map(int, input().split())
        coords.append([a, b])
    coords.sort(key = lambda x: (x[0], x[1])) #x좌표를 기준으로 좌표 정렬



N = int(input())
sum = 0

for i in range(N):
    sum += get_nulbi()
print(round(sum))

