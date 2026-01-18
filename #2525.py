hour, minute = map(int, input().split())
time_to_cook = int(input())
final_minute = minute + time_to_cook
if  final_minute >= 60:
    hour = hour + final_minute // 60
    if hour >= 24:
        hour = hour % 24
    final_minute = final_minute % 60


print(str(hour) + ' ' + str(final_minute))
