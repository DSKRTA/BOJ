a = int(input())
answer = []

for number in range(1, a+1):
    if 30%(number+1) == 0:
        answer.append(number)

for ans in answer:
    print(ans)