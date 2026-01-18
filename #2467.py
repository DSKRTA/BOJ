import random
N = int(input())
listonum = list(map(int, input().split()))
listonum.sort()
left = 0
right = len(listonum) - 1
listoclosest_values = []
min_sum = float('inf') #양의 무한대의 값

while left < right:
    current_sum = listonum[left] + listonum[right]
    if abs(current_sum) < abs(min_sum):
        min_sum = current_sum
        listoclosest_values = [(listonum[left], listonum[right])]
    elif abs(current_sum) == abs(min_sum):
        listoclosest_values.append((listonum[left], listonum[right]))

    if current_sum == 0:
        break
    elif current_sum < 0:
        left += 1
    else: 
        right -= 1
        
random_value = random.choice(listoclosest_values)
print(str(random_value[0]) + ' ' + str(random_value[1]))