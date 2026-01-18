def find_best_employee ():
    n =int(input())
    list_of_people = list(list(map(int, input().split())) for _ in range(n))
    list_of_people.sort()
    count = 1
    min_interview = list_of_people[0][1]
    for i in range(1, n):
        if list_of_people[i][1] < min_interview:
            count += 1
            min_interview = list_of_people[i][1]
    return count

T = int(input())
answer =[]
for _ in range(T):
    answer.append(find_best_employee())

for ans in answer:
    print(ans)
             
