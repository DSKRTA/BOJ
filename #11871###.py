N = int(input())
nums = list(map(int, input().split()))

def grundy(n: int)-> int:
    return (n+1) // 2 if n % 2 == 1 else (n-2) // 2

xor = 0
for num in nums:
    xor ^= grundy(num)

print("cubelover" if xor == 0 else "koosaga")

'''
ans = 0
for i in p:
    ans ^= ((i + 1) // 2 if i & 1 else (i - 2) // 2)
print("koosaga" if ans else "cubelover")
'''