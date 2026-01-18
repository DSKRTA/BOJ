#교준이네 집 주변에 N개의 라면 공장 i번 공장에서 Ai개 라면을 사려고 함
#1. i번 공장에서 라면을 하나 구매한다. 비용 3
#2. i번 공장과 i+1 공장에서 각각 하나씩 비용 5
#3. i번 공장 i+1 i+2공장에서 각각 하나씩 비용 7
# 연속되는 공장에서는 한번에 구매하는 것이 비용을 최소화할 수 있음
#N-2, N-1, N으로 range를 점점 늘려가며 index 오류의 경우의 수를 배제한다
N = int(input())
list_of_ramen_fac = list(map(int, input().split()))
cost = 0

for i in range(N-2):
    if list_of_ramen_fac[i+1] > list_of_ramen_fac[i+2]:
        count = min(list_of_ramen_fac[i], list_of_ramen_fac[i+1] - list_of_ramen_fac[i+2])
        cost += 5* count
        list_of_ramen_fac[i] -= count
        list_of_ramen_fac[i+1] -= count
        
    count = min(list_of_ramen_fac[i], list_of_ramen_fac[i+1], list_of_ramen_fac[i+2])
    cost += 7* count
    list_of_ramen_fac[i] -= count
    list_of_ramen_fac[i+1] -= count
    list_of_ramen_fac[i+2] -= count

for i in range(N-1):
    count = min(list_of_ramen_fac[i], list_of_ramen_fac[i+1])
    cost +=5*count
    list_of_ramen_fac[i] -= count
    list_of_ramen_fac[i+1] -= count

for i in range(N):
    cost += 3*list_of_ramen_fac[i]

print(cost)