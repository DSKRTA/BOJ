N = int(input())
list_of_dots = [2]
for i in range(1, N+1):
    new_dot = 2* int(list_of_dots[i-1]) - 1 
    list_of_dots.append(new_dot)
# 2 3(1+2) 5(2+3) 9(4+5)
ans_dot = list_of_dots[N]
print(ans_dot**2)