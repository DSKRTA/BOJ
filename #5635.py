# 입력받을 사람의 수
n = int(input())

# 사람 정보를 담을 리스트
people = []

# 각 사람의 이름과 생일을 입력받기
for _ in range(n):
    name, day, month, year = input().split()
    # 생일을 year, month, day 순으로 저장하여 나중에 정렬하기 쉽게 함
    people.append((name, int(year), int(month), int(day)))

# 생일을 기준으로 정렬 (연도, 월, 일 순서로)
people.sort(key=lambda x: (x[1], x[2], x[3]))

# 가장 나이가 많은 사람은 첫 번째, 가장 어린 사람은 마지막
print(people[-1][0])
print(people[0][0])
