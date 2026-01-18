def solve_cup_holder(N, seats):
    cup_holders = 1  # Start with 1 for the leftmost cup holder
    i = 0
    while i < N:
        if seats[i] == 'S':
            cup_holders += 1
            i += 1
        else:  # 'L'
            cup_holders += 1
            i += 2  # Skip the next seat as it's part of the couple seat
    
    # Return the minimum of total people and available cup holders
    return min(N, cup_holders)

# Input
N = int(input())
seats = input().strip()

# Solve and output
result = solve_cup_holder(N, seats)
print(result)