import sys

N = int(sys.stdin.readline())
numbers = []
for _ in range(N):
    number = int(sys.stdin.readline())
    numbers.append(number)
numbers.sort()

for num in numbers:
    print(num)