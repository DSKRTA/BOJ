def dfs(i, curr_result, add, sub, mul, div):
    global max_value, min_value

    if i == n:
        max_value = max(max_value, curr_result)
        min_value = min(min_value, curr_result)
        return
    
    if add:
        dfs(i+1, curr_result + numbers[i], add-1,sub,mul,div)
    if sub:
        dfs(i+1, curr_result - numbers[i], add, sub-1, mul, div)
    if mul:
        dfs(i+1, curr_result * numbers[i], add, sub, mul -1, div)
    if div:
        if curr_result < 0:
            dfs(i+1, -(-curr_result // numbers[i]), add, sub, mul, div-1)
        else:
            dfs(i+1, curr_result // numbers[i], add, sub, mul, div-1)

n = int(input())
numbers = list(map(int, input().split()))
add, sub, mul, div = map(int, input().split())
max_value = -float('inf')
min_value = float('inf')

dfs(1, numbers[0], add, sub, mul, div)
print(max_value)
print(min_value)

#https://docs.ultralytics.com/