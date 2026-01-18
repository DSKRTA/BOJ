t = int(input())
answer = []
for _ in range(t):
    string =input()
    answer.append(string[0]+string[-1])

for ans in answer:
    print(ans)