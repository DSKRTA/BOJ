import sys

def ccw(p1, p2, p3):
    """세 점이 이루는 방향을 판단하는 CCW 함수"""
    return (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p2[1] - p1[1]) * (p3[0] - p1[0])

def convex_hull(points):
    """그레이엄 스캔을 사용한 Convex Hull 계산"""
    points.sort()  # x좌표 오름차순, y좌표 오름차순 정렬
    
    lower = []  # 아래쪽 껍질
    for p in points:
        while len(lower) >= 2 and ccw(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    upper = []  # 위쪽 껍질
    for p in reversed(points):
        while len(upper) >= 2 and ccw(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    return lower[:-1] + upper[:-1]  # 중복되는 시작점/끝점 제거

# 입력 처리
n = int(sys.stdin.readline().strip())
points = [tuple(map(int, sys.stdin.readline().split())) for _ in range(n)]

# 볼록 껍질 계산 후 개수 출력
hull = convex_hull(points)
print(len(hull))
