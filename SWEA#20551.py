'''
def numberofcandies(a, b, c):
    count = 0
    if b == 1 or c==1:
        return -1
    elif a < b < c:
        return 0
    else:
        while b>=c:
            b -= 1
            count += 1
            if a >= b:
                a -= 1
                count += 1
        return count
    
N = int(input())
result = []
for cases in range(N):    
    a, b, c = map(int, input().split())
    result.append(numberofcandies(a, b, c))

for res in result():
    print(res)
'''
city_info = [('서울', 9700),('부산', 5000), ('인천', 4000), ('용인', 1500), ('대전', 1531)]
city_info.sort(key = lambda x: x[1], reverse= True)
average_popul = sum([pop for city, pop in city_info ])/len(city_info)
print('최대인구: {0}, 인구: {1} 천명'.format(city_info[0][0], city_info[0][1]))
print('최소인구: {0}, 인구: {1} 천명'.format(city_info[-1][0], city_info[-1][1]))
print('리스트 도시 평균 인구: {0} 천명'.format(average_popul))
#zip()을 풀기 위해선 unzip1, unzip2 = zip(*이미zip된객체) 하면 각각의 튜플로 나뉨
