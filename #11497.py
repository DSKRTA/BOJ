def tong_namu():
    K = input()
    K = int(K)
    list_of_tong = list(map(int, input().split()))
    list_of_tong.sort(reverse = True)
    max_level = 0
    #양 쪽 끝을 큰 수부터 하나씩 채워나가는 방식 
    left=[]
    right = []
    for i in range(K):
        if i%2 ==0:
            left.append(list_of_tong[i])
        else:
            right.append(list_of_tong[i])
    new_tong = left + right[::-1]
    #최댓 차이를 구하는 과정인데 맨 처음과 맨 끝의 차이를 기준점으로 두어 for 루프가 복잡해지지 않게 한다.
    max_level = new_tong[0] - new_tong[K-1]
    for j in range(1, K):
        max_level = max(max_level, abs(new_tong[j]-new_tong[j-1]))
    return max_level
T = int(input())
answer = []

for _ in range(T):
    answer.append(tong_namu())

for ans in answer:
    print(ans)
