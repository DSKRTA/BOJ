'''상근이는 설탕 공장에서 설탕을 배달하고 있다. 상근이는 지금 사탕가게에 설탕을 정확하게 n킬록램을 배달해야한다. 설탕공장에서 만드는 설탕은 봉지에 담겨져 있다. 
봉지에는 3kg와 5kg 봉지가 있다. 최대한 적은 봉지를 이용하여 배송을 하려고할 떄 Nkg를 배송할 떄 봉지를 몇 개 가져가야하는지 프로그램을 작성하시오'''

def minimum_sugar_bags(N):
    max_five_kg_bags = N // 5
    for five_kg_bags in range(max_five_kg_bags, -1, -1):
        remaining_weight = N - (five_kg_bags * 5)
        if remaining_weight % 3 == 0:
            three_kg_bags = remaining_weight // 3
            return five_kg_bags + three_kg_bags
    return -1

N = int(input())
result = minimum_sugar_bags(N)
print(result)
