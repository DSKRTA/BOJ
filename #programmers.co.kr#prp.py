def solution(keymap, targets):
    min_keypress = {}
    for keys in keymap:
        for index, char in enumerate(keys):
            if char not in min_keypress:
                min_keypress[char] = index + 1 
            else:
                min_keypress[char] = min(min_keypress[char], index + 1)
    
    result = []
    for target in targets:
        total_keypress = 0
        for char in target:
            if char in min_keypress:
                total_keypress += min_keypress[char]
            else:
                total_keypress = -1
                break
        result.append(total_keypress)
    
    return result

# 생각을 잘 해보자 문자 하나하나마다 어차피 정해진 
# 최솟값이 있는 것이니 그냥 각각의 문자에 value를 지정하여 그 값을 불러오면 된다