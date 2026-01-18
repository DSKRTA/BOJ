'''N = int(input())
list_of_gift = list(map(int, input().split()))
date_to_use = list(map(int, input().split()))
date_to_use_gift = {date_to_use[i]: i for i in range(N)}
sorted_date_to_use_gift = dict(sorted(date_to_use_gift.items()))
date_extended = 0

for keys in sorted_date_to_use_gift.keys():
    sequence = sorted_date_to_use_gift.get(keys)
    if keys > list_of_gift[sequence]:
        if (keys - list_of_gift[sequence])% 30 == 0:
            date_extended += (keys -list_of_gift[sequence]) // 30
        else:
            date_extended += (keys -list_of_gift[sequence]) // 30 + 1

print(date_extended)'''

import sys
import math
input = sys.stdin.readline
n = int(input())

rest = list(map(int, input().split())) # 남은 기간
plan = list(map(int, input().split())) # 계획일
arr = []

for r, p in zip(rest, plan): # 기간과 계획을 묶음
    arr.append([r, p])

arr = sorted(arr, key=lambda x : (x[1], x[0])) 
# 계획일을 기준으로 정렬, 계획이 같으면 남은기간 순으로 정렬

p = arr[0][0] # 구간 최댓값 정의
th = arr[0][1] # 구간 기준점 정의
cnt = 0
for i in range(n):
    if th > arr[i][0]: # 남은 기간이 기준점보다 짧다면 연장
        tmp = math.ceil((th - arr[i][0]) / 30)
        cnt += tmp
        arr[i][0] += tmp * 30
    
    p = max(p, arr[i][0])
		
    # 다음 계획일의 구간의 값이 달라진다면 구간 기준점 재정의
    if i+1 < n and arr[i][1] != arr[i+1][1]:
        th = max(p, arr[i+1][1])
print(cnt)