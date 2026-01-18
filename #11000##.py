#골드 문제는 맞는데 1931 참고해서 하면 될 듯
'''
import sys
N = sys.stdin.readline()
N = int(N)
list_of_classes = []
num_of_classses = 0

for i in range(N):
    a, b = map(int, sys.stdin.readline().split())
    list_of_classes.append([a, b])

num_of_classses = len(list_of_classes)
list_of_classes.sort(key=lambda x: (x[0], x[1])) #시작 시간을 기준으로 정렬하고 만약 시작 시간이 같다면 끝 시간을 보고 정렬
for i in range(len(list_of_classes)-1):
    for j in range(1,len(list_of_classes)):
        if list_of_classes[i][1]==list_of_classes[j][0]:
            num_of_classses = num_of_classses - 1

print(num_of_classses)
이중 루프는 시간 복잡도를 과도하게 높게 만든다
'''
import sys
import heapq
# Read the number of classes
N = int(sys.stdin.readline())
list_of_classes = []
organizedlist = [[0,0]]
# Read the start and end times of each class
for _ in range(N):
    a, b = map(int, sys.stdin.readline().split())
    list_of_classes.append((a, b))

list_of_classes.sort()
end_times = []
for start, end in list_of_classes:
    if end_times and end_times[0]<= start:
        heapq.heappop(end_times)
    heapq.heappush(end_times, end)
num_of_classrooms = len(end_times)

print(num_of_classrooms)
#힙 공부 좀 더 해보자잉 좆되게 헷갈리네 이거 edx가면 있을 듯

