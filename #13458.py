N = int(input())
number_of_students = list(map(int, input().split()))
B, C = map(int, input().split())
total_count = 0

for number in number_of_students:
    count = 1
    number = number - B
    if number > 0:
        if number %C != 0:
            count += number //C +1
        else:
            count += number//C
    total_count += count

print(total_count)
