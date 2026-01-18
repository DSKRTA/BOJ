N = int(input())
M = int(input())

ans3 = N * (M % 10)
ans4 = N * ((M//10)%10)
ans5 = N * (M//100)
ans6 = ans3 + 10* ans4 + 100 * ans5
print(ans3)
print(ans4)
print(ans5)
print(ans6)