#무작위로 숫자 받기
from random import *
random() * 45 # 0.0 이상 45.0 미만의 임의의 값을 생성
randrange(1, 45) # 1이상 45미만의 값을 생성
randint(1, 45) #1이상 45이하의 정수를 생성

#자료구조
#자료 구조들 사이에서 서로 바꾸는 법
menu = {'coffe', "juice", "milk"} #set
menu = list(menu) #list
menu = tuple(menu) #tuple
menu = set(menu) #다시 set

#리스트 여러가지 값을 하나의 변수에 입력
#.index()를 활용하여 특정 값이 어디에 있는지 확인 가능
#.count() 를 활용하여 특정 값이 몇 개나 존재하는지 확인 가능
subway = [20, 30, 50]
subway.append(70) #리스트 맨 뒤에 값 추가
subway.insert(1, 70) #하면 subway = [20, 70, 30, 50]
subway.pop() # 뒤에서부터 하나씩 뺴는 함수 실제로 튀어 나오니까 출력도 가능
subway.sort() # 오름차순정렬
rdlist = [[0,1], [2,3], [4,5]]
rdlist.sort(key=lambda x: (x[1], x[0])) #이러면 리스트안에 있는 리스트의 두번쨰값을 기준으로 정렬 가능
subway.reverse() #거꾸로
subway.clear() #싹 다 삭제
subway.extend(rdlist) #하나의 리스트로 합치는 것도 가능
#어떤 리스트 안에 있는 요소들을 공백으로 구분하여 출력하고 싶을 때 사용하자
lista = ['a', 'b', 'c']
print(' '.join(lista))
#만약 요소들의 dt가 str이면 상관 없지만 숫자라면 str()함수를 아래 예시처럼 적용해줘야한다.
listb = [1, 2, 3]
print(' '.join(map(str, listb)))
#1 2 3
a = [10, 20, 30]
b = [40, 50]
c = a + b # c = [10, 20, 30, 40, 50]
a[1:2] = [200, 201] #a = [10, 200, 201, 30]

#사전 (dictionary)
cabinet = {4: 'tjdals', 300: 'wngud'}
cabinet[4] # tjdals
cabinet.get(4) # tjdals이 나오고 원한 키가 없으면 None을 출력하고 프로그램은 진행된다
cabinet.get(5, '없어요 없어') #이렇게 하면 None 대신 내가 원한 문자열이 출력됨
# .keys() key들만, .values() value들만, .items() 전부 다 
cabinet.clear() # 다 삭제
#sorted_date_to_use_gift = dict(sorted(date_to_use_gift.items())) 정렬할 때는 이렇게

#튜플 (내용 변경과 추가가 불가능, 하지만 속도가 더 빠름)
(height, weight, gender) = (6, 183, 'male')

# 집합 (set)
#서로 다른 두 리스트에서 교집합, 차집합을 찾고 싶을 떄는 set(집합)을 활용하자
# 어떤 상황이든지 존재 여부를 따질 때는 set을 사용하는 것이 시간 복잡도를 유의미하게 줄여준다.
exlist = ['Charlie', 'Delta', 'Echo']
setA = {'Alpha', 'Bravo', 'Charlie'}
setB = set(exlist)
# 교집합 구하기
listofDB = sorted(setA & setB)
Gyojiphap = setA.intersection(setB)
#합집합 구하기
Hapjiphap = setA.union(setB)
hapjiphap3 = sorted(setA | setB)
#차집합 구하기
chazip = sorted(setA-setB)
chazip2 = setA.difference(setB)
# .remove()를 통해 특정 값을 지정하여 삭제하거나 .add()로 특정 값을 추가하는 것도 가능

#문자열
#'' 혹은 "" 안에 들어가는 자료가 문자열이다 """ 세 번을 이용하면 여러줄을 받을 수 있다.
# 문자열에서 인덱스는 항상 0부터 시작한다. 
sentence = 'miss'
#sentence[0] = 'm' 
#sentence[0:2] = 'mi'
#sentence[0:] = 'miss' 0부터 끝까지
#sentence[-2:] = 'ss' 맨 뒤에서 2번째부터 끝까지
sentence.lower() #다 소문자로
sentence.upper() #다 대문자로
sentence[0].isupper() # 특정 인덱스 번호에 해당하는 문자가 대문자이면 True를 리턴
sentence.replace('mi', 'do') # 문장려의 특정 부분을 대체하는 함수
index = sentence.index('s') #특정 문자가 어느 위치에 있는 지 확인 가능
index2 = sentence.index("s", index + 1) #첫번째 s 다음부터 특정 문자를 찾는 함수
sentence.find('') # 똑같이 원하는 값을 찾을 떄 이용하는 함수인데 find는 없으면 -1을 리턴하고 프로그램을 지속되지만 index는 없으면 오류가 뜬다
#인덱스 슬라이싱하고 바로 [::-1] 을 이어서 작성하면 그 자료가 뒤집어짐
word = 'word'
word[len(word)//2+1:][::-1]

# (+ 또는 ,) ,는 띄어쓰기가 강제됨
#다양하게 출력하는 방법
#1
print('%d개의 %s' %(20, '장난감')) # %d에 %뒤 값을 넣음 d는 정수, s는 문자열, c는 한 글자 
#2
print("I am {} years old it's {} right now".format(30, 2024))
#3
print("I am {age} years old, I like the color {color}".format(age = 20, color = 'Red'))
#4
age = 20
color = 'red'
print(f"I am {age} years old, I like the color {color}")
print('%03d' %age, end = ' ') #무조건 세자리로 출력하고 싶을 때
#반올림이 하고 싶다면 
round() 
#무조건 올리고 싶다면 
math.ceil()
#무조건 내린다(소수점 버리고 싶다면)
math.floor()
#소수점 둘쨰 자리까지 출력하는 방법( 만약 0이라면 0까지 출력되게)
res = 65.67
print(format(res, ".2f"))
#or
import math
print((math.floor(res)*100) // 100)
#\n : 줄 바꿈, \" : "를 문자열을 선언하는 단위가 아닌 그저 기호로 인식 같은 원리로 \도 가능
#\r : 커서를 맨 앞으로 이동 예를 들어 Red apple\rPine = Pineapple이됨
#\b : 한 글자 삭제 redd\bapple = redapple
print(' '.join(map(str, listb)))



#INPUT 
# 입력 받은 변수는 global(전역) 변수이다
#외부로부터 입력을 받을 떄는 input() 함수를 사용하는 것이 일반적이다.
a = input() # 터미널에서 입력한 값이 a라는 변수에 할당된다
# 5
# a = 5

#입력되는 줄을 수를 알지 못할 때는 
'''
while True:
    Try:

    except EOFError:
        break
형식을 활용하자
'''

#한 번의 입력으로 둘 이상의 변수들에 값을 할당하고 싶을 때는 map() 함수와 split() 함수를 이용한다.
a, b = map(int, input().split()) #map 함수는 들어온 요소요소에 동일한 함수를 적용시키는 함수이니 적용시킬 합수(ex. int())를 입력해줘야한다. 
# 5 10 
# a = 5, b = 10

# 입력은 int 형으로 받고 자료 자체는 list형태로 저장하고 싶다면 아래와 같은 활용도 가능하다.
listonum = list(map(int, input().split()))
# 5 10 35 47 59 
# listonum = [5, 10, 35, 47, 59]

#만약 input이 timeout을 초래한다면 sys.stdin.readline()을 이용하자
#공백을 두고 입력된 세 개의 정수를 각각 다른 변수에 저장하는 경우
import sys
n, m , k = map(int, sys.stdin.readline().split())
#여러개의 줄로 입력된 문자열(k줄)을 리스트에 저장하는 경우 
k = int(sys.stdin.readline())
data = [sys.stdin.readline().strip() for i in range(k)] 
#특정 개수(r)의 정수를 입력 받아 2차원 리스트에 저장
data2 = []
r = int(sys.stdin.readline())
for i in range (r):
    data2.append(list(map(int, sys.stdin.readline().split())))
# 2
# 1 2 3 
# 6 7 8 
# [[1,2,3], [6,7,8]]

#HEAPQ
#이건 공부를 다시 해보아야할 듯
#일단 힙은 규칙을 가지는 트리형식의 자료구조로 최소힙이 기본이다. 

from itertools import combinations
combinations(list, 3) #이렇게 하면 리스트 안에 있는 원소들 중 세개로 만들 수 있는 원소의 조합을 모두 생성함

# Stack이란
#Last In First Out 실제로 stack안에 있는 요소들 중 마지막에 입력된 아이만 운용 가능

'''
백트래킹:
재귀를 이용해 가능한 모든 선택지들을 탐색하면서 조건에 맞는 해를 찾는 방법
가능한 모든 연산자 배치 조합을 시도하기 떄문에 문제에서 요구한 대로 모든 경우의 수를 탐색할 수 있다

원리: 
1. 재귀적 탐색 
    각 단계에서 가능한 모든 연산자를 선택하여 다음 단계로 넘어감
2. 상태 저장 및 복구
    함수가 호출될 때마다 현재까지의 상태를 저장하고 다음 상태로 넘어간 뒤 다시 이전상태로 돌아온다
    이전 상태를 복구하며 다른 선택지를 탐색할 수 있게 함

재귀 함수가 호출 될 때 현재의 상태를 스택에 저장한다
새로운 함수를 호출하면 그 함수는 새로운 상태에서 작업을 수행한다
함수는 자동으로 호출된 지점으로 돌아가고 스택에 저장된 이전 상태를 복구한다
'''

'''
깊이 우선 탐색
스택을 사용하는 탐색 방법
시작 노드를 방문 처리하고 스택에 담는다
최상단 노드를 확인한다. 방문하지 않은 인접 노드가 있다면 그 노드를 스택에 넣고 방문처리한다
없다면 스택에서 최상단 노드를 뺀다
'''

'''1. 경로 압축 (Path Compression)
경로 압축은 find 연산 중에 발생하는 최적화 기법으로, 모든 노드가 직접 루트 노드를 가리키도록 조정하는 것입니다. 이를 통해 트리의 깊이가 줄어들고, 이후의 find 연산이 더 빠르게 이루어집니다.

작동 방식
초기 상태: 처음에는 각 요소가 자신을 루트로 가집니다.
find 호출 시:
노드가 자신의 부모를 루트로 가리키지 않으면, 재귀적으로 부모를 찾아 올라갑니다.
이 과정에서 탐색하는 모든 노드의 부모를 루트로 직접 연결합니다.
예시
다음은 경로 압축의 예시입니다:

def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])  # 경로 압축
    return parent[x]
처음에: 1 → 2 → 3 → 4 형태로 연결되어 있다고 가정합시다.
find(1)을 호출하면, 경로 압축에 의해 1, 2, 3이 직접 루트 노드 4를 가리키도록 변경됩니다.
결과적으로 트리의 구조가 1 → 4, 2 → 4, 3 → 4로 단순화되어, 이후 탐색은 더 빠르게 수행됩니다.
2. 유니온 바이 랭크 (Union by Rank)
유니온 바이 랭크는 두 집합을 합칠 때 트리의 높이를 최소화하기 위한 전략입니다. 두 집합의 루트를 비교하여 높이가 낮은 쪽을 높이가 높은 쪽에 연결하는 방식입니다.

작동 방식
초기 상태: 각 요소의 랭크를 0으로 설정합니다.
합집합 연산 시:
두 집합의 루트를 찾습니다.
각 루트의 랭크를 비교하여, 랭크가 낮은 루트를 랭크가 높은 루트 아래에 연결합니다.
랭크가 같다면, 하나의 루트를 다른 루트 아래에 연결하고 랭크를 증가시킵니다.
예시
다음은 유니온 바이 랭크의 예시입니다:

def union(parent, rank, x, y):
    rootX = find(parent, x)
    rootY = find(parent, y)

    if rootX != rootY:
        if rank[rootX] > rank[rootY]:
            parent[rootY] = rootX
        elif rank[rootX] < rank[rootY]:
            parent[rootX] = rootY
        else:
            parent[rootY] = rootX
            rank[rootX] += 1
만약 두 트리의 루트 랭크가 다르다면, 낮은 랭크의 트리를 높은 랭크의 트리에 연결합니다.
랭크가 같다면, 둘 중 하나를 선택하여 랭크를 증가시킵니다.

장점
시간 복잡도:

경로 압축과 유니온 바이 랭크를 함께 사용하면 find와 union 연산의 평균 시간 복잡도가 거의 O(1)에 가깝게 줄어듭니다.
이 두 가지 기법을 사용한 유니온-파인드는 m개의 연산(합집합 및 탐색)에 대해 O(m * α(n))의 시간 복잡도를 가지며, 여기서 α(n)은 역 아커만 함수로, 매우 천천히 증가하는 함수입니다. 따라서 실질적으로 상수 시간 복잡도로 간주됩니다.
효율적인 관리:

큰 규모의 집합을 다룰 때에도 효율적으로 합집합 및 탐색 연산을 수행할 수 있습니다.
이러한 최적화 기법은 특히 네트워크 연결 문제, 최소 신장 트리, 동적 연결성 문제 등 다양한 분야에서 널리 활용됩니다.'''

'''
동적프로그래밍이란
복잡한 문제를 더 작은 하위 문제로 나누어 해결하고 그 결과를 저장하여 전체 문제를 효율적으로 해결하는 기법
주로 최적화 문제에서 사용됨

핵심 개념

1. 중복되는 하위 문제
큰 문제를 해결하기 위해 여러 작은 하위 문제를 반복해서 해결해야할 때 각 하위 문제의 결과를 Memoization 기법을 통해 저장
2. 최적 부분 구조
문제의 최적 해가 그 문제의 하위 문제들의 최적 해로부터 만들어질 수 있는 경우
큰 문제의 해를 구하기 위해 작은 문제들의 최적의 해를 사용함

구현 방법

1. 탑 다운 방식
재귀와 Memoization을 사용하여 필요한 결과만 계산한다.
계산된 결과는 저장해두고 동일한 하위 문제가 다시 등장할 때는 저장된 결과를 사용한다
2. 바텀 업 방식
작은 하위 문제부터 차례대로 해결해 나가며 최종 문제를 해결하는 방법
일반적으로 이 방식이 더 효율적 더 자주 사용
'''