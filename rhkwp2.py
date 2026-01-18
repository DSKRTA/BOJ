def get_square(a, b, c): #a, b, c라는 매개변수를 입력 받고 각각을 제곱한 값을 리턴하는 함수이다.
    return a**2, b**2, c**2

a, b, c = 1, 2, 3 #a, b, c를 각각 사용자에게 공백으로 구분된 형태로 입력을 받고 싶다면 a, b, c = map(int, input().split())로 수정하면 된다.
a_sq, b_sq, c_sq = get_square(a, b, c)
print(a, '제곱 :', a_sq, ',', b, '제곱 :', b_sq, ',' , c, '제곱 :', c_sq)


list = [82, 27, 90, 30, 87, 56]
print(list)
want = input('최대값을 원하면 max, 최소값을 원하면 min을 입력하시오:')

def getMinMax(list, want):
    if want == 'max':
        return max(list) #리스트의 최댓값을 구해주는 내장함수 max()를 사용하여 최댓값을 구하여 리턴한다
    elif want == 'min':
        return min(list) # 리스트의 최솟값을 구해주는 내장함수 min()를 사용하요 최솟값을 구하고 리턴한다.
    else:
        return 'Error: 잘못된 명령입니다.' # 올바르지 않은 명령이 들어왔을 때는 문제가 있다는 사실을 알리는 문자열을 리턴할 수 있게 해준다

print(getMinMax(list, want))


import numpy as np

# 주어진 행렬 A를 예시로 계산
A = np.array([[5, 9, 0, -6],
              [6, 4, 4, -5],
              [1, 2, -1, -2],
              [-2, 1, 0, 3]])

# 여인수 행렬 계산 (역행렬을 이용한 방법)
adj_A = np.linalg.inv(A).T * np.linalg.det(A)

print(adj_A)
