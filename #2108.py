import sys
from collections import Counter

# 입력 받기
n = int(sys.stdin.readline())
numbers = [int(sys.stdin.readline()) for _ in range(n)]

# 1. 산술평균 (반올림)
mean = round(sum(numbers) / n)

# 2. 중앙값
numbers.sort()
median = numbers[n // 2]

# 3. 최빈값
count = Counter(numbers)
modes = count.most_common()

# 최빈값이 여러 개일 경우 처리
if len(modes) > 1 and modes[0][1] == modes[1][1]:
    mode = modes[1][0]
else:
    mode = modes[0][0]

# 4. 범위
range_value = numbers[-1] - numbers[0]

# 출력
print(mean)
print(median)
print(mode)
print(range_value)
