'''
N = int(input())
SGnum = list(map(int, input().split()))
M = int(input())
Given_num = list(map(int, input().split()))
for i in range(M):
    if Given_num[i] not in SGnum:
        Given_num[i] = 0
    else:
        Given_num[i] = 1
print(' '.join(map(str, Given_num)))
'''

N = int(input())
SGnum = set(map(int, input().split())) 
M = int(input())
Given_num = list(map(int, input().split()))

result = [1 if num in SGnum else 0 for num in Given_num]

print(' '.join(map(str, result)))

