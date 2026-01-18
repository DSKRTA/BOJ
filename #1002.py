import math
T = int(input())
answer_list = []
def find_answer():
    x1, y1, r1, x2, y2, r2 = map(int, input().split())
 
    distance = math.sqrt((x2 - x1)** 2 + (y2 - y1) **2)

    if distance > r1 + r2 or distance < abs(r1 - r2):
        return '0'
    elif distance == 0 and r1 == r2:
        return '-1'
    elif distance == r1 +r2 or distance == abs(r1-r2):
        return '1'
    else:
        return '2'
    
for _ in range(T):
    answer_list.append(find_answer())

for ans in answer_list:
    print(ans)
