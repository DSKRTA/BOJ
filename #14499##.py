# 주어진 입력을 받습니다.
N, M, x, y, K = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
commands = list(map(int, input().split()))

# 주사위의 초기 상태
dice = [0] * 6

# 동, 서, 북, 남 방향에 대한 좌표 변화
dx = [0, 0, -1, 1]
dy = [1, -1, 0, 0]

# 주사위를 굴리는 함수
def roll_dice(direction):
    global dice
    if direction == 0:  # 동
        dice[0], dice[2], dice[3], dice[5] = dice[3], dice[0], dice[5], dice[2]
    elif direction == 1:  # 서
        dice[0], dice[2], dice[3], dice[5] = dice[2], dice[5], dice[0], dice[3]
    elif direction == 2:  # 북
        dice[0], dice[1], dice[4], dice[5] = dice[4], dice[0], dice[5], dice[1]
    elif direction == 3:  # 남
        dice[0], dice[1], dice[4], dice[5] = dice[1], dice[5], dice[0], dice[4]

# 주사위를 이동하고 출력하는 함수
def move_and_print():
    global x, y
    for command in commands:
        nx = x + dx[command - 1]
        ny = y + dy[command - 1]

        # 맵을 벗어나는 경우 무시
        if not (0 <= nx < N and 0 <= ny < M):
            continue

        # 주사위를 굴리고 좌표를 갱신
        roll_dice(command - 1)
        x, y = nx, ny

        # 주사위 바닥면과 맵의 값을 처리
        if board[x][y] == 0:
            board[x][y] = dice[5]
        else:
            dice[5] = board[x][y]
            board[x][y] = 0

        # 주사위 윗면 출력
        print(dice[0])

# 이동 및 출력 수행
move_and_print()
