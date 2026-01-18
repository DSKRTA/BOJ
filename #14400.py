num_of_point = int(input())
list_of_x = []
list_of_y = []

for _ in range(num_of_point):
    x, y = map(int, input().split())
    list_of_x.append(x)
    list_of_y.append(y)

list_of_x.sort()
list_of_y.sort()

center_coord_x = list_of_x[num_of_point//2]
center_coord_y = list_of_y[num_of_point//2]

total_distance = 0
for i in range(num_of_point):
    total_distance += abs(center_coord_x - list_of_x[i]) + abs(center_coord_y - list_of_y[i])

print(total_distance)