t = int(input())

result = []
for _ in range(t):
    x1, y1, x2, y2 = map(int, input().split())

    num_of_planets = int(input())
    planet_info = []
    for _ in range(num_of_planets):
        px, py, r = map(int, input().split())
        planet_info.append((px, py, r))
    
    count = 0
    for x, y, r in planet_info:
        start_inside = ((x1 - x)**2 + (y1 - y)**2) < r**2
        end_inside = ((x2 - x)**2 + (y2 - y)**2) < r**2
        if start_inside != end_inside:
            count += 1

    result.append(count)

for res in result:
    print(res)