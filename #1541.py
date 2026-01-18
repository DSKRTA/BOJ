def solution(expression):
    numbers = []
    for x in expression.split('-'):
        numbers.append(sum(map(int, x.split('+'))))
    return numbers[0] - sum(numbers[1:])
expression = input()
print(solution(expression))