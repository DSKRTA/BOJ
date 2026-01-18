import sys
list = []
T = sys.stdin.readline()
for i in range(int(T)):
    a, b = map(int, sys.stdin.readline().split())
    c = a + b
    list.append(c)

for num in range(len(list)):
    print(list[num])