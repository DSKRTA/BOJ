#1
import sys
N = int(sys.stdin.readline())
list_of_town_and_people = [list(map(int, sys.stdin.readline().split())) for _ in range(N)]
distance = []


for i in range(N):
    dist = 0
    for j in range(N):
        dist += abs(list_of_town_and_people[i][0] - list_of_town_and_people[j][0]) * list_of_town_and_people[j][1] 
    distance.append([i+1, dist])

distance.sort(key=lambda x: (x[1], x[0]))
print(distance[0][0])


#2
import sys
N = int(sys.stdin.readline())
list_of_town_and_people = [list(map(int, sys.stdin.readline().split())) for _ in range(N)]

list_of_town_and_people.sort(key=lambda x: x[0])
total_people = sum(town[1] for town in list_of_town_and_people)
cumulative_people = 0
town_list= []
for town, people in list_of_town_and_people:
    cumulative_people += people
    if cumulative_people >= total_people / 2:
        town_list.append(town)

town_list.sort()
print(town_list[0])

# the difference between #1 and #2 is the Time Complexity. 
# For #1, it's O(N^2) and for #2 it's 0(N)
# HUGE DIFFERENCE

