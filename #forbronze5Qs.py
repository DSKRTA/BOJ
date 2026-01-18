#1330
'''a, b = map(int, input().split())
if a>b:
    print('>')
elif a < b :
    print('<')
else: 
    print('==')
'''

#25314
'''N = int(input())
times = N//4
howmanylong = "long " * times
print( str(howmanylong) + 'int')'''

#10952
'''
import sys
lista = []
while True:
    a, b = map(int, sys.stdin.readline().split())
    if a==0 and b == 0:
        break
    c = a + b
    lista.append(c)
for i in range(len(lista)):
    print(lista[i])
'''
#2438
'''
N = input()
N = int(N)
for i in range(1, N+1):
    print('*' * i)
'''
#2742
'''
N = input()
N = int(N)
for i in range(0, N, -1):
    print(i)
'''
#14681
'''
x = int(input())
y = int(input())
if x> 0 and y> 0:
    print('1')
elif x < 0 and y>0:
    print('2')
elif x< 0 and y < 0:
    print('3')
else:
    print('4')
'''
'''
A = int(input())
B = int(input())
C = A + B
print(C)
'''
#3046
'''R1, S = map(int, input().split())
R2 = 2*S - R1
print(R2)'''

#10950
'''
N = int(input())
answer = []
for _ in range(N):
    a,b = map(int, input().split()) 
    answer.append(a+b)
for ans in answer:
    print(ans)
    '''