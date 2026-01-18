answer = []
while True:
    try:
        A, B, C = map(int, input().split())
        max_jumps = max(B - A, C - B) - 1
        answer.append(max_jumps)
    except EOFError:
        break

for ans in answer:
    print(ans)
