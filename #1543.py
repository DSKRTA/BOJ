import sys

original = sys.stdin.readline().strip()
tofind = sys.stdin.readline().strip()
count = 0
index = 0

while index <= len(original) - len(tofind):
    if original[index:index + len(tofind)] == tofind:
        count += 1
        index += len(tofind)
    else:
        index += 1

print(count)