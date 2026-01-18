listofD = []
listofB = []
listofDB = []
D, B = map(int, input().split())
for i in range(D):
    listofD.append(input())
for k in range(B):
    listofB.append(input())

if D >= B:
    for i in range(D):
        if listofD[i] in listofB:
            listofDB.append(listofD[i])
else:
    for i in range(B):
        if listofB[i] in listofD:
            listofDB.append(listofB[i])

listofDB.sort()
print(len(listofDB))
for names in range(len(listofDB)):
    print(listofDB[names])

#시간 복잡도가 N*M에서 N+M로 축소
'''# 리스트를 집합으로 변환하여 교집합을 구하는 방식으로 개선
D, B = map(int, input().split())
listofD = [input().strip() for _ in range(D)]
listofB = [input().strip() for _ in range(B)]

# 집합을 사용하여 교집합을 구함
setD = set(listofD)
setB = set(listofB)

# 교집합 구하기
listofDB = sorted(setD & setB)

# 결과 출력
print(len(listofDB))
for name in listofDB:
    print(name)
'''