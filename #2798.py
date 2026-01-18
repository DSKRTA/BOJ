from itertools import combinations
N, M = map(int, input().split())
list_of_numbers = list(map(int, input().split()))
possible_sum = []
for comb in combinations(list_of_numbers, 3):
    card_sum = sum(comb)
    if card_sum <= M:
        possible_sum.append(card_sum)

print(max(possible_sum))