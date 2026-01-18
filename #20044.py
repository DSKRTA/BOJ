n = int(input())
list_student = list(map(int, input().split()))
list_student.sort()
left = 0
right = 2 * n - 1
new_list =[]
while left < right:
    value = list_student[left] + list_student[right]
    new_list.append(value)
    left += 1
    right -= 1
print(min(new_list))