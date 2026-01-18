def solution(friends, gifts):
    # 친구별로 준 선물 수, 받은 선물 수 초기화
    given = {friend: 0 for friend in friends}
    received = {friend: 0 for friend in friends}

    # 선물 기록 처리
    for gift in gifts:
        giver, receiver = gift.split()
        given[giver] += 1
        received[receiver] += 1

    # 다음 달 선물 수 계산을 위한 초기화
    next_month_received = {friend: 0 for friend in friends}

    # 친구 쌍별로 선물 주고받기 처리
    for i in range(len(friends)):
        for j in range(i + 1, len(friends)):
            friend1 = friends[i]
            friend2 = friends[j]
            
            # 각 친구 쌍의 선물 주고받은 수
            gifts_from_1_to_2 = sum(1 for gift in gifts if gift == f"{friend1} {friend2}")
            gifts_from_2_to_1 = sum(1 for gift in gifts if gift == f"{friend2} {friend1}")
            
            if gifts_from_1_to_2 > gifts_from_2_to_1:
                next_month_received[friend2] += 1
            elif gifts_from_2_to_1 > gifts_from_1_to_2:
                next_month_received[friend1] += 1
            else:
                # 선물 지수를 비교하여 결정
                gift_index_1 = given[friend1] - received[friend1]
                gift_index_2 = given[friend2] - received[friend2]
                
                if gift_index_1 < gift_index_2:
                    next_month_received[friend1] += 1
                elif gift_index_2 < gift_index_1:
                    next_month_received[friend2] += 1
                # 지수도 같으면 아무도 받지 않음

    # 가장 많은 선물을 받는 친구의 선물 수 반환
    return max(next_month_received.values())

# 예시 사용
friends = ["A", "B", "C"]
gifts = ["A B", "A B", "B C", "C A", "A B", "B A"]
print(solution(friends, gifts))  # 결과는 다음 달에 가장 많은 선물을 받는 친구가 받을 선물의 수
