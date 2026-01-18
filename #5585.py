N = int(input())
money = int(1000) - N
count = 0

max_500_yen = money // 500
max_100_yen = (money % 500) // 100
max_50_yen = (money % 100) // 50
max_10_yen = (money % 50) // 10
max_5_yen = (money%10) // 5
max_1_yen = (money%5)
count = max_500_yen + max_100_yen + max_50_yen + max_10_yen + max_5_yen + max_1_yen
print(count)