import math
D, H, W = map(int, input().split())
X = (D**2 / (H**2 + W**2))**(1/2)
actual_H = math.floor(H * X)
actual_W = math.floor(W * X)
print(actual_H, actual_W)