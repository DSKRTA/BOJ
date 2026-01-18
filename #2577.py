A = int(input())
B = int(input())
C= int(input())
answer = A * B * C
answer = str(answer)
count_dict = {0:0, 1:0, 2:0, 3:0, 4:0, 5:0, 6:0, 7:0, 8:0, 9:0}
for i in range(len(answer)):
    count_dict[int(answer[i])] += 1

for val in count_dict.values():
    print(val)