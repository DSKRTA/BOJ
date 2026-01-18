def find_point(A, B, C):
    if B >= C:
        return -1
    profit = C-B
    return A//profit + 1

A, B, C =map(int, input().split())
print(find_point(A, B, C))    
