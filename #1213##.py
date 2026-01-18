def create_palindrome(s):
    freq = {}
    for char in s:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    middle = ""
    half_palindrome = ""

    # 홀수 빈도수 문자 찾기
    odd_count = 0
    for count in freq.values():
        if count % 2 != 0:
            odd_count += 1

    if odd_count > 1:
        return "I'm Sorry Hansoo"

    # 팰린드롬의 반쪽과 가운데 문자 만들기
    for char in sorted(freq.keys()):
        count = freq[char]
        if count % 2 != 0:
            middle = char
        half_palindrome += char * (count // 2)

    # 반쪽짜리 팰린드롬을 만들어서 뒤집은 것과 붙임
    return half_palindrome + middle + half_palindrome[::-1]

# 입력 받고 함수 호출
s = input().strip()
result = create_palindrome(s)
print(result)
