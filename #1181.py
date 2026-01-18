import sys
N = int(sys.stdin.readline())
total_letter= []
for _ in range(N):
    letter = sys.stdin.readline().strip()
    length = len(letter)
    total_letter.append([letter, length])

total_letter.sort(key=lambda x: (x[1], x[0]))

for letter, length in total_letter:
    print(letter)

#인공지능 피셜 맞다 하지만 백준피셜 틀렸다 ==> 응 내가 맞아 병신아