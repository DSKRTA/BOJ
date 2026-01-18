nine_numbers = list(int(input()) for _ in range(9))
max_number = 0
loc = 0

for i in range(9):
    if nine_numbers[i] > max_number:
        max_number = nine_numbers[i]
        loc = i+1

print(max_number)
print(loc)
