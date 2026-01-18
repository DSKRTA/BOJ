n = int(input())

check_list = {}
answer = []
for _ in range(n):
    name, status = input().split()    
    check_list[name] = status

for working_name, state in check_list.items():
    if state == 'enter':
        answer.append(working_name)

answer.sort(reverse=True)

for ans in answer:
    print(ans)
