# Import sys for fast input reading
import sys
input = sys.stdin.read

data = input().split()

N = int(data[0])

meetings = []
index = 1
for i in range(N):
    begin = int(data[index])
    end = int(data[index + 1])
    meetings.append((begin, end))
    index += 2

# Sort the meetings by their end times (and by start times if end times are the same)
meetings.sort(key=lambda x: (x[1], x[0])) #이걸 이해해야 할 듯

# Initialize variables
count = 0
last_end_time = 0

# Iterate through sorted meetings and count non-overlapping ones
for start, end in meetings:
    if start >= last_end_time:
        count += 1
        last_end_time = end

# Print the result
print(count)


