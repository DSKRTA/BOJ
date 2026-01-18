C = int(input())
answer = []
for _ in range(C):
    list_of_scores = list(map(int, input().split()))
    the_key = list_of_scores[0]
    list_of_scores.remove(the_key)
    count = 0
    for i in range(len(list_of_scores)):
        if list_of_scores[i] > (sum(list_of_scores) / the_key):
            count += 1
    answer.append(count/the_key * 100)

for ans in answer:
    print(str(format(ans, ".3f")) + '%' )
    
