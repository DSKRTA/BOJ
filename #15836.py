N, M= map(int, input().split())
MatrixA = [list(map(int, input().split())) for _ in range(N)]
M, K = map(int, input().split())
MatrixB = [list(map(int, input().split())) for _ in range(M)]
MatrixC = [[0] * K for _ in range(N)]
 
for i in range(N):
    for j in range(K):
            for k in range(M):
                MatrixC[i][j] += MatrixA[i][k] * MatrixB[k][j]

for row in MatrixC:
     print(" ".join(map(str, row)))