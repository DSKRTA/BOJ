N = int(input())
F = int(input())
list_of_possible_numbers = []
for number in range((N // 100) * 100, (N//100 + 1) * 100):
    if number % F == 0:
        list_of_possible_numbers.append(number)

list_of_possible_numbers.sort()
if list_of_possible_numbers[0]-(N//100)*100< 10:
    print('0' + str(list_of_possible_numbers[0]-(N//100)*100))
else:
    print(list_of_possible_numbers[0]-(N//100)*100) 