s = list(input())
t = list(input())

while len(s) < len(t):
    if t[len(t)-1] == 'B':
        t.pop()
        t = t[::-1]
    else:
        t.pop()

if s == t:
    print(1)
else:
    print(0)