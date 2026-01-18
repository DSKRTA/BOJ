w, h = map(int, input().split())
p, q = map(int, input().split())
t = int(input())
Tw=t%(2*w)
Th=t%(2*h)

p = p+Tw
q = q+Th
if p > w:
     p = 2*w - p
if p < 0: 
     p= -p
if q > h: 
     q = 2*h - q
if q < 0: 
     q = -q
print(p, q)