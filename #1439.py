S = list(input())
count = 0
loc = 1

while loc < len(S):
    if S[loc] != S[loc-1]:
        count += 1
    loc += 1

count = (count+1) // 2
       
print(count)