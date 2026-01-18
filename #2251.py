A, B, C = map(int, input().split())

visited = [[False] * (B+1) for _ in range(A+1)] # c의 값은 a와 b의 값만 가지고도 알 수 있으니 (c = C- (a+b)) a b의 값을 기반으로 한 2차원 리스트만 있어도 됨
answer = set() # 조합의 특성 상 중복되는 값은 한 번만 입력이 되기에 조합을 사용. list라면 if not in else 식으로 써야함

def dfs(a, b, c):
    if visited[a][b]:
        return
    visited[a][b] = True

    if a == 0:
        answer.add(c)
    
    #모든 가능한 행동들 하나하나 처리
    #a->b
    if a+b > B:
        dfs(a+b-B, B, c)
    else:
        dfs(0, a+b, c)
    
    # a->c
    if a+c > C:
        dfs(a+c - C, b, C)
    else:
        dfs(0, b, a+c)

    # b->a
    if a+b > A:
        dfs(A, a+b-A, c)
    else:
        dfs(a+b, 0, c)
    
    # b->c
    if b+c > C:
        dfs(a, b+c-C, C)
    else:
        dfs(a, 0, b+c)
    
    # c->a
    if c+a > A:
        dfs(A, b, c+a - A)
    else:
        dfs(c+a, b, 0)
    
    # c->b
    if c+b > B:
        dfs(a, B, c+b - B)
    else:
        dfs(a, c+b, 0)
    
dfs(0, 0, C)

# 조합으로 모은 답들을 list로 변환하고, 오름차순으로 정렬된 리스트 안의 값들을 공백으로 구분하여 출력한다
answer = list(answer)
answer.sort()
print(' '.join(map(str, answer)))