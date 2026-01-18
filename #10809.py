word = input()
new_dict = {}
for i in range(len(word)):
    if word[i] not in new_dict:
        new_dict[word[i]] = i

alphabet = 'abcdefghijklmnopqrstuvwxyz'

answer = []

for char in alphabet:
    if char in new_dict.keys():
        answer.append(new_dict[char])
    else:
        answer.append(-1)

string_answer = str(answer[0])

for i in range(1, 26):
    string_answer = string_answer + ' ' + str(answer[i])

print(string_answer)

