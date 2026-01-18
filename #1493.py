def fill_box(l, w, h, blocks):
    blocks.sort(reverse=True, key=lambda x: x[0])  # 블록 크기 순서대로 정렬
    total_count = 0
    volume = l * w * h  # 상자의 전체 부피
    used_volume = 0

    for i in range(len(blocks)):
        size = 2**blocks[i][0] # 블록의 한 변 크기
        count = blocks[i][1]  # 해당 블록 크기의 개수

        if volume <= used_volume:
            break  # 상자를 이미 채웠다면 종료

        max_count = (l//size)*(w//size)*(h//size)  # 현재 크기로 채울 수 있는 최대 개수
        max_count -= used_volume // (size ** 3)  # 이미 채워진 공간 제외
        use_count = min(count, max_count)

        used_volume += use_count * (size ** 3)
        total_count += use_count

    # 상자를 다 채웠는지 확인
    if used_volume == volume:
        return total_count
    else:
        return -1

l, w, h = map(int, input().split())
t = int(input())
blocks = []
for _ in range(t):
    exponent, quantity = map(int, input().split())
    blocks.append([exponent, quantity])
fill_box(l, w, h, blocks)


import sys
input = sys.stdin.readline


length, width, height = map(int, input().split())
total = length * width * height
N = int(input())
cube = [tuple(map(int, input().split())) for _ in range(N)]
cube.sort(reverse=True)

answer, total_now = 0, 0
for c_idx, c_cnt in cube:
    total_now *= 8 # 다음 순서 = 이전 정육면체 부피의 1/8이므로 이전까지의 개수에 8을 곱해줌 (예 : 4*4*4 1개 = 2*2*2 8개)
    c_len = 2**c_idx
    
    cnt_limit = (length // c_len) * (width // c_len) * (height // c_len) - total_now # 현재 공간에 채울 수 있는 개수 - 지금까지 채운 개수
    cnt_limit = min(c_cnt, cnt_limit) # 실제로 채우기 가능한 개수
    
    answer += cnt_limit
    total_now += cnt_limit

if total_now == total:
    print(answer)
else:
    print(-1)