def wordchecker():
    isit = True
    word = input()
    wordlist = []
    for i in range(len(word)):
        if word[i] not in wordlist:
            wordlist.append(word[i])
        elif word[i] in wordlist and word[i] == word[i-1]:
            continue
        else:
            isit = False
            break
    return isit

N = int(input())
groupword = 0
for k in range(N):
    checkcheck = wordchecker()
    if checkcheck == True:
        groupword += 1
print(groupword)

