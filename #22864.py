# 입력값 받기
A, B, C, M = map(int, input().split())

fatigue = 0  
work = 0     

# 24시간 반복
for _ in range(24):
    if fatigue + A <= M:
        fatigue += A
        work += B
    else:
        fatigue -= C
        if fatigue < 0:
            fatigue = 0  

print(work)
