"""
n = int(input())
numbers = []
for _ in range(n):
    num = int(input())
    numbers.append(num)

numbers.sort()
new_num = []
zeros = []
index_list = []

for num in numbers:
    if num == 0:
        index = numbers.index(min(numbers))
        index_list.append(index)
        zeros.append(numbers[index])

for index in index_list:
    numbers.remove(numbers[index])

for i in range(len(numbers)):
    if numbers[i] > 1:
        new_num.append(numbers[i])
        numbers[i] = 0

new_num.sort(reverse=True)
total = 0

for i in range(len(new_num)//2):
    total += new_num[2*i] * new_num[2*i+1]

print(sum(numbers)+total)"""

n = int(input())
positive = []
negative = []
ones = 0
zeros = 0

for _ in range(n):
    num = int(input())
    if num>1:
        positive.append(num)
    elif num ==1:
        ones += 1
    elif num == 0:
        zeros += 1
    else:
        negative.append(num)

positive.sort(reverse =True)
negative.sort()

result = 0

for i in range(0, len(positive), 2):
    if i+1 < len(positive):
        result += positive[i]*positive[i+1]
    else:
        result += positive[i]

if len(negative) % 2 == 1 and zeros > 0:
    negative.pop()
    zeros -=1

for i in range(0, len(negative), 2):
    if i+1 < len(negative):
        result += negative[i] * negative[i+1]
    else:
        result += negative[i]

result += ones

print(result)