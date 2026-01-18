# 모든 가능한 경우를 직접 구하는 경우 (단 시간 복잡도가 O(N*M)이다)
N = int(input())
list_of_house = list(map(int, input().split()))
list_of_house.sort()
min_distance = float('inf')

for i in range(list_of_house[0], list_of_house[N-1]):
    total_distance = 0
    for j in range(N):
        distance = abs(i - list_of_house[j])
        total_distance += distance
    
    if total_distance < min_distance:
        min_distance = total_distance
        min_location = i

print(min_location)

# 중앙값이 항상 최솟값을 가지게 된다.
N = int(input())
list_of_house = list(map(int, input().split()))
list_of_house.sort()

# 중앙값 선택
if N % 2 == 1:
    min_location = list_of_house[N // 2]
else:
    min_location = list_of_house[N // 2 - 1]

print(min_location)