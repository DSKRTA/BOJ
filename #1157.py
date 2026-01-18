theword = list(input().upper())  # Convert all to uppercase and store in list
char_count = {}

# Count the occurrences of each character
for char in theword:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

# Find the character with the maximum count
max_count = max(char_count.values())
most_frequent = [k for k, v in char_count.items() if v == max_count]

# Check if there's a tie for the most frequent character
if len(most_frequent) > 1:
    print('?')
else:
    print(most_frequent[0])


