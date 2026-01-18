#N 개의 섬을 모두 여행하기 위해선 N-1개의 해안가를 이용해야하니 가장 비싼 비용이 드는 도로를 제외한 나머지 비용들의 합을 구한다.
N = int(input())
list_of_cost = list(map(int, input().split()))
list_of_cost.sort()
list_of_cost.pop()
print(sum(list_of_cost))
