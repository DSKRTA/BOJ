T = int(input())
ans_list = []
for i in range(T):
    A, B = map(int, input().split())
    C = A + B
    ans_list.append(C)

for i in range(len(ans_list)):
    print("Case #" + str(i+1) + ": " + str(ans_list[i]))