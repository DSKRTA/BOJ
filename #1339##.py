n = int(input())
words = [input().strip() for _ in range(n)]

alpha_weights = {}
for word in words:
    length = len(word)
    for i in range(length):
        char = word[i]
        if char in alpha_weights:
            alpha_weights[char] += 10 ** (length - i - 1)
        else:
            alpha_weights[char] = 10 ** (length - i - 1)

# 가중치가 높은 순서로 정렬
sorted_alpha = sorted(alpha_weights.items(), key=lambda x: x[1], reverse=True)

# 숫자 할당 (9부터 시작해서 0까지)
num = 9
alpha_to_num = {}
for char, weight in sorted_alpha:
    alpha_to_num[char] = num
    num -= 1

# 단어의 합 계산
total_sum = 0
for word in words:
    value = 0
    for char in word:
        value = value * 10 + alpha_to_num[char]
    total_sum += value

print(total_sum)

'''내 생각은 뭐냐면 일단 각각의 리스트안 리스트의 길이의 차를 구해서 그 차를 기반으로 높은 자리수에 존재하는 알파벳에 높은 수를 할당하고 딕셔너리에 저장. 그리고 남는 숫자 자리들은 딕셔너리에 존재하지 않는 수라면 큰 것부터 차례대로 그냥 넣어버리면 되는거 아닌가 근데 구현을 못하겠노
'''


