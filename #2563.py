paper = [[0]*100 for k in range(100)]
# [0][0][0]~'''~[0][0][0]가 100줄 

m = int(input())

for i in range(m):
    x, y = map(int, input().split())
    for j in range(x, x+10):
        for h in range(y, y+10):
            paper[j][h] = 1

area = 0
for row in paper:
    area += sum(row)

print(area)