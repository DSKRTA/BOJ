N, M = map(int, input().split())
dogam = {}
for i in range(N):
    pokemon = input()
    dogam[i+1] = pokemon
    dogam[pokemon] = i+1

answer = []
for i in range(M):
    question = input().strip()
    if question.isdigit():
        answer.append(dogam[int(question)])
    else:
        answer.append(dogam[question])
for ans in answer:
    print(ans)