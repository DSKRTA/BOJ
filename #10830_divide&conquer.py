import sys
input = sys.stdin.readline

# Function to multiply two N×N matrices with modulo 1000
def matrix_multiply(A, B, N):
    result = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            for k in range(N):
                result[i][j] += A[i][k] * B[k][j]
            result[i][j] %= 1000  # Apply modulo after each element computation
    return result

# Function to compute A^B using exponentiation by squaring
def matrix_power(A, B, N):
    if B == 1:
        # Return A with elements modulo 1000 (base case)
        return [[x % 1000 for x in row] for row in A]
    
    # If B is even, compute (A^(B/2))^2
    if B % 2 == 0:
        half = matrix_power(A, B // 2, N)
        return matrix_multiply(half, half, N)
    # If B is odd, compute A * (A^(B-1))
    else:
        half = matrix_power(A, B - 1, N)
        return matrix_multiply(A, half, N)

# Read input
N, B = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(N)]

# Compute the result
result = matrix_power(A, B, N)

# Print the result
for row in result:
    print(*row)