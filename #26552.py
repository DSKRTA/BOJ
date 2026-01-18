def find_next_number(num):
    while '0' in str(int(num) +1):
        num = int(num) + 1
        num = str(num)
    return int(num)+1

T =int(input())
answer = []

for _ in range(T):
    answer.append(find_next_number(input()))

for ans in answer:
    print(ans)
    
