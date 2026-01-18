input_string = input()
if len(input_string) // 10 == 0:
    iter = len(input_string) //10
else:
    iter = len(input_string) //10 + 1

for i in range(iter-1):
    print(input_string[10*i:10*(i+1)])
print(input_string[10*(iter-1):])