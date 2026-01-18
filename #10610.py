K = list(input())
new_K = list(int(K[i]) for i in range(len(K)))

if 0 not in new_K or sum(new_K) % 3 != 0:
    print(-1)
else:
    new_K.sort(reverse = True)
    print(''.join(map(str, new_K)))

