'''def solution(data, ext, val_ext, sort_by):
    answer = []
    number_of_data = len(data)
    if ext == 'code':
        for i in range(number_of_data):
            if data[i][0] < val_ext:
                answer.append(data[i])
    elif ext == 'date':
        for j in range(number_of_data):
            if data[j][1] < val_ext:
                answer.append(data[j])
    elif ext == 'maximum':
        for k in range(number_of_data):
            if data[k][0] < val_ext:
                answer.append(data[k])
    else:
        for z in range(number_of_data):
            if data[z][0] < val_ext:
                answer.append(data[z])
    
    if sort_by == 'code':
        answer.sort(key = lambda x: x[0])

    elif sort_by == 'date':
        answer.sort(key = lambda x: x[1])

    elif sort_by == 'maximum':
        answer.sort(key = lambda x: x[2])
    
    else: 
        answer.sort(key=lambda x: x[3])
    return answer
    '''
def solution(data, ext, val_ext, sort_by):
    ext_map = {'code': 0, 'date': 1, 'maximum': 2, 'remain' : 3}  # ext에 따른 인덱스 매핑
    sort_map = {'code': 0, 'date': 1, 'maximum': 2, 'remain' : 3} # sort_by에 따른 인덱스 매핑

    ext_index = ext_map.get(ext)
    filtered_data = [item for item in data if item[ext_index] < val_ext]
    sort_index = sort_map.get(sort_by)
    filtered_data.sort(key=lambda x: x[sort_index])

    return filtered_data
