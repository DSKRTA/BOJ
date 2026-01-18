n, m = map(int, input().split())
book_loc = list(map(int, input().split()))

negative = []
positive = []

for book in book_loc:
    if book<0:
        negative.append(book)
    else:
        positive.append(book)

negative.sort()
positive.sort(reverse = True)

max_distance = 0

if negative:
    max_distance = max(max_distance, abs(negative[0]))
if positive:
    max_distance = max(max_distance, positive[0])

distance = 0

for i in range(0, len(negative), m):
    distance += abs(negative[i]) *2

for i in range(0, len(positive), m):
    distance += positive[i] *2

distance -= max_distance #마지막에 제일 멀리 있는 책은 한 번만 계산, 그래야 최소가되니까

print(distance)