import sys

n = int(sys.stdin.readline())
set_answer = set(map(int, sys.stdin.readline().split()))
m = int(sys.stdin.readline())
list_two = list(map(int, sys.stdin.readline().split()))
answer = []

for num in list_two:
    if num in set_answer:
        answer.append(1)
    else:
        answer.append(0)

for ans in answer:
    print(ans)
